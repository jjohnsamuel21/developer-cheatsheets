# React.js Interview Cheatsheet

> From reconciliation internals to hooks, state management, and Next.js — everything for the interview

---

## 1. React Fundamentals

```jsx
// JSX is syntactic sugar for React.createElement()
const element = <h1 className="title">Hello</h1>;
// Compiles to:
const element = React.createElement('h1', { className: 'title' }, 'Hello');

// Virtual DOM → Reconciliation → Real DOM
// 1. State change triggers re-render (new vDOM tree)
// 2. React diffs new vDOM vs previous vDOM (diffing algorithm)
// 3. Only real DOM updates for changed nodes (minimal DOM writes)

// React Fiber (React 16+): new reconciliation engine
// - Splits work into small units (fibers)
// - Can pause, resume, abort, prioritize work
// - Enables concurrent features (Suspense, startTransition)

// Keys — tell React which items changed in lists
const items = ['a', 'b', 'c'];
// WRONG: key={index} — if list is reordered, index changes, React re-mounts
items.map((item, i) => <li key={i}>{item}</li>)
// CORRECT: key={stableId}
items.map((item) => <li key={item.id}>{item.name}</li>)
```

---

## 2. Components

```jsx
// Functional component (modern, preferred)
function Greeting({ name, age = 18 }) {   // Destructure props, default values
    return <h1>Hello, {name}! You are {age}</h1>;
}

// Children prop
function Card({ title, children }) {
    return (
        <div className="card">
            <h2>{title}</h2>
            <div className="body">{children}</div>
        </div>
    );
}

// Usage:
<Card title="My Card">
    <p>Card content here</p>
</Card>

// Class component (still needed for Error Boundaries)
class MyComponent extends React.Component {
    // Lifecycle methods
    constructor(props) {
        super(props);
        this.state = { count: 0 };
    }

    componentDidMount() { /* After first render — fetch data, subscribe */ }
    componentDidUpdate(prevProps, prevState) { /* After every re-render */ }
    componentWillUnmount() { /* Cleanup before removal */ }
    shouldComponentUpdate(nextProps, nextState) { /* Return false to skip re-render */ }

    render() { return <div>{this.state.count}</div>; }
}

// Fragments — return multiple elements without extra DOM node
function List() {
    return (
        <>
            <dt>Term</dt>
            <dd>Definition</dd>
        </>
    );
}
```

---

## 3. State & useState

```jsx
import { useState } from 'react';

function Counter() {
    const [count, setCount] = useState(0);           // initial value
    const [user, setUser] = useState(null);           // null for async data
    const [data, setData] = useState(() => {          // lazy initializer — runs once
        return JSON.parse(localStorage.getItem('data') || '{}');
    });

    // ⚠️ State is IMMUTABLE — never mutate directly!
    // WRONG:
    count++;  // Won't trigger re-render!
    user.name = "Alice";  // Mutating state object!

    // CORRECT: always create new value
    setCount(count + 1);
    setUser({ ...user, name: "Alice" });

    // Functional update — use when next state depends on previous
    // WRONG (stale closure risk in loops/async):
    setCount(count + 1);
    // CORRECT:
    setCount(prev => prev + 1);

    // Batching (React 18): multiple setStates in event handlers are batched
    function handleClick() {
        setCount(c => c + 1);
        setUser(null);
        // Only ONE re-render! (Both updates batched)
    }

    // ⚠️ State updates are ASYNCHRONOUS — console.log after setState shows old value
    setCount(10);
    console.log(count);  // Still old value! Not 10 yet.
}
```

---

## 4. useEffect

```jsx
import { useEffect, useState } from 'react';

function UserProfile({ userId }) {
    const [user, setUser] = useState(null);

    // ── Dependency array variants ─────────────────────────────
    useEffect(() => { /* runs after EVERY render */ });
    useEffect(() => { /* runs ONCE after mount */ }, []);
    useEffect(() => { /* runs when userId changes */ }, [userId]);

    // ── Data fetching pattern ─────────────────────────────────
    useEffect(() => {
        let cancelled = false;  // Prevent state update after unmount

        async function fetchUser() {
            try {
                const res = await fetch(`/api/users/${userId}`);
                const data = await res.json();
                if (!cancelled) setUser(data);
            } catch (err) {
                if (!cancelled) console.error(err);
            }
        }

        fetchUser();

        return () => { cancelled = true; };  // Cleanup function
    }, [userId]);

    // ── Event listener pattern ────────────────────────────────
    useEffect(() => {
        function handleResize() {
            setWindowWidth(window.innerWidth);
        }
        window.addEventListener('resize', handleResize);
        return () => window.removeEventListener('resize', handleResize);  // Cleanup!
    }, []);

    // ── useEffect timing ─────────────────────────────────────
    // useEffect: fires AFTER browser paint (async) — use for data fetching, subscriptions
    // useLayoutEffect: fires BEFORE browser paint (sync) — use for DOM measurements, animations

    // ⚠️ React StrictMode in dev mode runs effects TWICE (mount → unmount → mount)
    // This helps catch missing cleanup functions
}
```

---

## 5. useRef

```jsx
import { useRef, useEffect } from 'react';

function TextInput() {
    // ── DOM ref — access/manipulate DOM node ─────────────────
    const inputRef = useRef(null);

    useEffect(() => {
        inputRef.current.focus();  // Focus input on mount
    }, []);

    function handleClick() {
        inputRef.current.select();  // Select text
    }

    return <input ref={inputRef} onClick={handleClick} />;
}

// ── Mutable value without re-render ──────────────────────────
function Timer() {
    const intervalRef = useRef(null);
    const [count, setCount] = useState(0);

    function start() {
        intervalRef.current = setInterval(() => {
            setCount(c => c + 1);
        }, 1000);
    }

    function stop() {
        clearInterval(intervalRef.current);  // Can access current value anytime
    }

    // useRef vs useState:
    // useRef: mutable, does NOT trigger re-render
    // useState: triggers re-render when changed

    // Store previous value
    const prevCount = useRef(count);
    useEffect(() => { prevCount.current = count; });  // After render
    // prevCount.current holds the value from previous render
}

// ── forwardRef — pass ref to child component ──────────────────
const FancyInput = React.forwardRef((props, ref) => (
    <input ref={ref} className="fancy" {...props} />
));

function Parent() {
    const ref = useRef(null);
    // Can now use ref.current to access the FancyInput's underlying DOM node
    return <FancyInput ref={ref} />;
}
```

---

## 6. useCallback & useMemo

```jsx
import { useCallback, useMemo } from 'react';

function ExpensiveComponent({ items, onSelect }) {
    // ── useMemo — memoize COMPUTED VALUE ─────────────────────
    const sortedItems = useMemo(
        () => [...items].sort((a, b) => a.name.localeCompare(b.name)),
        [items]  // Only re-compute when items changes
    );

    const stats = useMemo(() => ({
        total: items.reduce((sum, item) => sum + item.price, 0),
        count: items.length,
        average: items.length ? items.reduce((s, i) => s + i.price, 0) / items.length : 0,
    }), [items]);

    // ── useCallback — memoize FUNCTION ───────────────────────
    const handleSelect = useCallback((id) => {
        onSelect(id);
        console.log('Selected:', id);
    }, [onSelect]);  // New function only when onSelect changes

    return (
        <ItemList
            items={sortedItems}      // Memoized list
            onSelect={handleSelect}  // Stable function reference
        />
    );
}

// ⚠️ When to memoize (and when NOT to):
// DO: expensive calculations (sorting large arrays, complex derivations)
// DO: when passing to React.memo children (prevent unnecessary re-renders)
// DO: as dependencies of other hooks (stable references)
// DON'T: simple values (a + b) — memoization has its own cost
// DON'T: premature optimization — profile first!

// React.memo — skip re-render if props didn't change
const ItemList = React.memo(function ItemList({ items, onSelect }) {
    console.log("ItemList rendered");
    return items.map(item =>
        <button key={item.id} onClick={() => onSelect(item.id)}>{item.name}</button>
    );
});
// Without useCallback, new function reference on every parent render
// → ItemList re-renders even with React.memo (props "changed")

// React.memo with custom comparison
const Item = React.memo(
    ({ item, onSelect }) => <div onClick={() => onSelect(item.id)}>{item.name}</div>,
    (prevProps, nextProps) => prevProps.item.id === nextProps.item.id  // Custom comparison
);
```

---

## 7. Context API

```jsx
import { createContext, useContext, useState, useMemo } from 'react';

// Create context with default value
const AuthContext = createContext(null);
const ThemeContext = createContext('light');

// Provider component
function AuthProvider({ children }) {
    const [user, setUser] = useState(null);
    const [token, setToken] = useState(null);

    // Memoize context value to prevent unnecessary re-renders of consumers
    const value = useMemo(() => ({
        user,
        token,
        login: async (credentials) => {
            const data = await api.login(credentials);
            setUser(data.user);
            setToken(data.token);
        },
        logout: () => {
            setUser(null);
            setToken(null);
        },
    }), [user, token]);

    return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

// Custom hook for consuming context (best practice)
function useAuth() {
    const context = useContext(AuthContext);
    if (!context) {
        throw new Error('useAuth must be used within AuthProvider');
    }
    return context;
}

// Consumer
function Profile() {
    const { user, logout } = useAuth();
    return <div>Hello {user?.name} <button onClick={logout}>Logout</button></div>;
}

// Context performance pitfall:
// ALL consumers re-render when context VALUE changes
// Fix: split contexts by concern (don't put everything in one context)
const UserContext = createContext(null);   // user data (changes rarely)
const ActionsContext = createContext(null); // functions (stable, never changes)
```

---

## 8. useReducer

```jsx
import { useReducer } from 'react';

// Use useReducer when:
// - Complex state with multiple sub-values
// - Next state depends on previous in complex ways
// - Multiple actions affect the same state

const initialState = {
    count: 0,
    loading: false,
    error: null,
    data: null,
};

function reducer(state, action) {
    switch (action.type) {
        case 'INCREMENT':
            return { ...state, count: state.count + (action.payload ?? 1) };
        case 'FETCH_START':
            return { ...state, loading: true, error: null };
        case 'FETCH_SUCCESS':
            return { ...state, loading: false, data: action.payload };
        case 'FETCH_ERROR':
            return { ...state, loading: false, error: action.payload };
        case 'RESET':
            return initialState;
        default:
            throw new Error(`Unknown action type: ${action.type}`);
    }
}

function DataWidget() {
    const [state, dispatch] = useReducer(reducer, initialState);

    async function fetchData() {
        dispatch({ type: 'FETCH_START' });
        try {
            const data = await api.getData();
            dispatch({ type: 'FETCH_SUCCESS', payload: data });
        } catch (err) {
            dispatch({ type: 'FETCH_ERROR', payload: err.message });
        }
    }

    return (
        <div>
            {state.loading && <Spinner />}
            {state.error && <Error message={state.error} />}
            {state.data && <DataView data={state.data} />}
            <button onClick={fetchData}>Fetch</button>
        </div>
    );
}
```

---

## 9. Custom Hooks

```jsx
// Rules of Hooks:
// 1. Only call at TOP LEVEL (not inside if/loops/nested functions)
// 2. Only call from REACT FUNCTIONS (components or custom hooks)

// ── useFetch ──────────────────────────────────────────────────
function useFetch(url) {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        let cancelled = false;
        setLoading(true);

        fetch(url)
            .then(res => res.json())
            .then(data => { if (!cancelled) { setData(data); setLoading(false); } })
            .catch(err => { if (!cancelled) { setError(err); setLoading(false); } });

        return () => { cancelled = true; };
    }, [url]);

    return { data, loading, error };
}

// Usage:
const { data: users, loading, error } = useFetch('/api/users');

// ── useLocalStorage ───────────────────────────────────────────
function useLocalStorage(key, initialValue) {
    const [storedValue, setStoredValue] = useState(() => {
        try {
            const item = window.localStorage.getItem(key);
            return item ? JSON.parse(item) : initialValue;
        } catch {
            return initialValue;
        }
    });

    const setValue = useCallback((value) => {
        try {
            const valueToStore = typeof value === 'function' ? value(storedValue) : value;
            setStoredValue(valueToStore);
            localStorage.setItem(key, JSON.stringify(valueToStore));
        } catch (err) {
            console.error(err);
        }
    }, [key, storedValue]);

    return [storedValue, setValue];
}

// ── useDebounce ───────────────────────────────────────────────
function useDebounce(value, delay = 300) {
    const [debouncedValue, setDebouncedValue] = useState(value);

    useEffect(() => {
        const timer = setTimeout(() => setDebouncedValue(value), delay);
        return () => clearTimeout(timer);
    }, [value, delay]);

    return debouncedValue;
}

// Usage:
const debouncedSearch = useDebounce(searchInput, 500);
useEffect(() => {
    if (debouncedSearch) fetchSearchResults(debouncedSearch);
}, [debouncedSearch]);

// ── useIntersectionObserver ────────────────────────────────────
function useIntersectionObserver(options = {}) {
    const [isIntersecting, setIsIntersecting] = useState(false);
    const ref = useRef(null);

    useEffect(() => {
        const observer = new IntersectionObserver(
            ([entry]) => setIsIntersecting(entry.isIntersecting),
            options
        );
        if (ref.current) observer.observe(ref.current);
        return () => observer.disconnect();
    }, [options]);

    return [ref, isIntersecting];
}

// Usage (lazy loading):
const [imgRef, isVisible] = useIntersectionObserver({ threshold: 0.1 });
return <img ref={imgRef} src={isVisible ? src : undefined} />;
```

---

## 10. Performance Optimization

```jsx
import { lazy, Suspense, startTransition, useDeferredValue } from 'react';

// ── Code splitting ────────────────────────────────────────────
const HeavyComponent = lazy(() => import('./HeavyComponent'));

function App() {
    return (
        <Suspense fallback={<LoadingSpinner />}>
            <HeavyComponent />
        </Suspense>
    );
}

// ── startTransition (React 18) — mark updates as non-urgent ──
function SearchResults({ query }) {
    const [results, setResults] = useState([]);

    function handleSearch(e) {
        const value = e.target.value;
        // Urgent: update input immediately
        setSearchInput(value);
        // Non-urgent: filter results (can be interrupted)
        startTransition(() => {
            setResults(filterLargeList(value));
        });
    }
}

// ── useDeferredValue (React 18) — defer expensive computations ──
function SearchResults({ query }) {
    const deferredQuery = useDeferredValue(query);  // Lags behind query
    // deferredQuery updates only when browser is idle
    // UI stays responsive

    const results = useMemo(
        () => slowFilter(allItems, deferredQuery),
        [deferredQuery]
    );

    return <div>{results.map(r => <Result key={r.id} {...r} />)}</div>;
}

// ── Virtualization — only render visible items ────────────────
import { FixedSizeList } from 'react-window';

function VirtualList({ items }) {
    const Row = ({ index, style }) => (
        <div style={style}>{items[index].name}</div>
    );

    return (
        <FixedSizeList
            height={600}      // Container height
            width="100%"
            itemCount={items.length}
            itemSize={50}     // Each row height
        >
            {Row}
        </FixedSizeList>
    );
    // Renders only ~12 rows instead of 10,000!
}
```

---

## 11. Forms — React Hook Form

```jsx
import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';

// Schema validation with Zod
const schema = z.object({
    email: z.string().email('Invalid email'),
    password: z.string().min(8, 'Min 8 characters'),
    age: z.number().min(18, 'Must be 18+').max(120),
    role: z.enum(['user', 'admin']),
});

type FormData = z.infer<typeof schema>;

function LoginForm() {
    const {
        register,            // Register input
        handleSubmit,        // Wrap submit handler
        watch,               // Watch field values
        formState: { errors, isSubmitting, isDirty, isValid },
        reset,               // Reset to default
        setValue,            // Programmatically set value
        control,             // For Controller (custom components)
    } = useForm<FormData>({
        resolver: zodResolver(schema),
        defaultValues: { email: '', password: '', age: 18, role: 'user' },
        mode: 'onBlur',      // 'onChange' | 'onBlur' | 'onSubmit' | 'all'
    });

    const watchEmail = watch('email');  // Live watch

    const onSubmit = async (data: FormData) => {
        // data is fully validated and typed
        await api.login(data);
        reset();
    };

    return (
        <form onSubmit={handleSubmit(onSubmit)}>
            <input {...register('email')} placeholder="Email" />
            {errors.email && <span>{errors.email.message}</span>}

            <input {...register('password')} type="password" />
            {errors.password && <span>{errors.password.message}</span>}

            {/* Custom component — use Controller */}
            <Controller
                name="role"
                control={control}
                render={({ field }) => (
                    <Select {...field} options={['user', 'admin']} />
                )}
            />

            <button type="submit" disabled={isSubmitting || !isDirty}>
                {isSubmitting ? 'Submitting...' : 'Submit'}
            </button>
        </form>
    );
}
```

---

## 12. React Router v6

```jsx
import {
    BrowserRouter, Routes, Route, Link, NavLink,
    useNavigate, useParams, useSearchParams,
    useLocation, Outlet, Navigate
} from 'react-router-dom';

// App setup
function App() {
    return (
        <BrowserRouter>
            <Routes>
                <Route path="/" element={<Layout />}>
                    <Route index element={<Home />} />
                    <Route path="about" element={<About />} />
                    <Route path="users" element={<Users />} />
                    <Route path="users/:id" element={<UserDetail />} />
                    <Route path="users/:id/posts/:postId" element={<Post />} />

                    {/* Protected routes */}
                    <Route element={<ProtectedRoute />}>
                        <Route path="dashboard" element={<Dashboard />} />
                        <Route path="settings" element={<Settings />} />
                    </Route>
                </Route>
                <Route path="*" element={<NotFound />} />
            </Routes>
        </BrowserRouter>
    );
}

// Layout with Outlet (renders child route's component)
function Layout() {
    return (
        <div>
            <nav>
                <NavLink to="/" className={({ isActive }) => isActive ? 'active' : ''}>Home</NavLink>
                <NavLink to="/about">About</NavLink>
            </nav>
            <Outlet />  {/* Child route renders here */}
        </div>
    );
}

// Protected route pattern
function ProtectedRoute() {
    const { user } = useAuth();
    return user ? <Outlet /> : <Navigate to="/login" state={{ from: location }} replace />;
}

// Programmatic navigation
function LoginForm() {
    const navigate = useNavigate();
    const location = useLocation();

    async function onSubmit(data) {
        await api.login(data);
        const from = location.state?.from?.pathname || '/dashboard';
        navigate(from, { replace: true });
    }
}

// URL params and search params
function UserDetail() {
    const { id } = useParams();                        // /users/42 → id = "42"
    const [searchParams, setSearchParams] = useSearchParams();
    const tab = searchParams.get('tab') || 'profile'; // ?tab=posts

    return (
        <div>
            <p>User ID: {id}</p>
            <button onClick={() => setSearchParams({ tab: 'posts' })}>Posts tab</button>
        </div>
    );
}
```

---

## 13. State Management

```jsx
// ── Redux Toolkit ─────────────────────────────────────────────
import { createSlice, createAsyncThunk, configureStore } from '@reduxjs/toolkit';
import { Provider, useSelector, useDispatch } from 'react-redux';

// Async thunk
const fetchUsers = createAsyncThunk('users/fetchAll', async (_, { rejectWithValue }) => {
    try {
        const res = await fetch('/api/users');
        return await res.json();
    } catch (err) {
        return rejectWithValue(err.message);
    }
});

const usersSlice = createSlice({
    name: 'users',
    initialState: { list: [], loading: false, error: null },
    reducers: {
        addUser: (state, action) => {
            state.list.push(action.payload);  // Immer — "mutate" is safe here
        },
        removeUser: (state, action) => {
            state.list = state.list.filter(u => u.id !== action.payload);
        },
    },
    extraReducers: (builder) => {
        builder
            .addCase(fetchUsers.pending, (state) => { state.loading = true; })
            .addCase(fetchUsers.fulfilled, (state, action) => {
                state.loading = false;
                state.list = action.payload;
            })
            .addCase(fetchUsers.rejected, (state, action) => {
                state.loading = false;
                state.error = action.payload;
            });
    },
});

const store = configureStore({ reducer: { users: usersSlice.reducer } });

function UserList() {
    const dispatch = useDispatch();
    const { list, loading } = useSelector(state => state.users);

    useEffect(() => { dispatch(fetchUsers()); }, [dispatch]);

    return loading ? <Spinner /> : list.map(u => <User key={u.id} user={u} />);
}

// ── Zustand — simpler, less boilerplate ──────────────────────
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';

const useStore = create(
    devtools(
        persist(
            (set, get) => ({
                users: [],
                loading: false,
                fetchUsers: async () => {
                    set({ loading: true });
                    const data = await api.getUsers();
                    set({ users: data, loading: false });
                },
                addUser: (user) => set(state => ({ users: [...state.users, user] })),
                removeUser: (id) => set(state => ({
                    users: state.users.filter(u => u.id !== id)
                })),
            }),
            { name: 'user-store' }  // Persist key
        )
    )
);

function Component() {
    const { users, fetchUsers, addUser } = useStore();
    // ...
}

// ── TanStack Query (React Query) — server state ──────────────
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';

function UserList() {
    const { data: users, isLoading, error } = useQuery({
        queryKey: ['users'],              // Cache key
        queryFn: () => fetch('/api/users').then(r => r.json()),
        staleTime: 5 * 60 * 1000,        // Consider fresh for 5 min
        gcTime: 10 * 60 * 1000,          // Keep in cache 10 min
        refetchOnWindowFocus: true,
        retry: 3,
    });

    const queryClient = useQueryClient();

    const createUser = useMutation({
        mutationFn: (data) => fetch('/api/users', { method: 'POST', body: JSON.stringify(data) }).then(r => r.json()),
        onSuccess: (newUser) => {
            // Optimistic update
            queryClient.setQueryData(['users'], (old) => [...old, newUser]);
        },
        onError: () => {
            // Rollback on error
            queryClient.invalidateQueries({ queryKey: ['users'] });
        },
    });

    return isLoading ? <Spinner /> : users?.map(u => <User key={u.id} {...u} />);
}
```

---

## 14. Error Boundaries

```jsx
// Error boundaries catch errors in the render tree below them
// Can ONLY be class components (no hook equivalent yet)

class ErrorBoundary extends React.Component {
    state = { hasError: false, error: null };

    static getDerivedStateFromError(error) {
        return { hasError: true, error };
    }

    componentDidCatch(error, errorInfo) {
        // Log to error reporting service
        logger.error(error, errorInfo.componentStack);
    }

    render() {
        if (this.state.hasError) {
            return this.props.fallback || <h2>Something went wrong.</h2>;
        }
        return this.props.children;
    }
}

// Or use react-error-boundary library
import { ErrorBoundary } from 'react-error-boundary';

function ErrorFallback({ error, resetErrorBoundary }) {
    return (
        <div role="alert">
            <h2>Something went wrong</h2>
            <pre>{error.message}</pre>
            <button onClick={resetErrorBoundary}>Try again</button>
        </div>
    );
}

function App() {
    return (
        <ErrorBoundary
            FallbackComponent={ErrorFallback}
            onError={(error, info) => logToService(error, info)}
            onReset={() => { /* reset app state */ }}
        >
            <MyComponent />
        </ErrorBoundary>
    );
}
```

---

## 15. TypeScript with React

```tsx
// Component props typing
interface ButtonProps {
    label: string;
    onClick: () => void;
    variant?: 'primary' | 'secondary' | 'danger';
    disabled?: boolean;
    children?: React.ReactNode;
}

const Button: React.FC<ButtonProps> = ({ label, onClick, variant = 'primary', disabled }) => (
    <button className={`btn-${variant}`} onClick={onClick} disabled={disabled}>
        {label}
    </button>
);

// Generic components
interface SelectProps<T> {
    options: T[];
    getLabel: (item: T) => string;
    getValue: (item: T) => string;
    onChange: (value: string) => void;
}

function Select<T>({ options, getLabel, getValue, onChange }: SelectProps<T>) {
    return (
        <select onChange={e => onChange(e.target.value)}>
            {options.map(opt => (
                <option key={getValue(opt)} value={getValue(opt)}>{getLabel(opt)}</option>
            ))}
        </select>
    );
}

// Event typing
const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => e.target.value;
const handleClick = (e: React.MouseEvent<HTMLButtonElement>) => e.preventDefault();
const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => e.preventDefault();

// useRef typing
const inputRef = useRef<HTMLInputElement>(null);        // null — will be assigned by React
const valueRef = useRef<number>(0);                    // With initial value

// useState typing
const [user, setUser] = useState<User | null>(null);
const [items, setItems] = useState<Item[]>([]);

// Custom hook return type
function useUser(): { user: User | null; loading: boolean; error: string | null } {
    ...
}

// Discriminated union for props
type AlertProps =
    | { type: 'success'; message: string }
    | { type: 'error'; message: string; retry: () => void }
    | { type: 'info'; title: string; body: string };

function Alert(props: AlertProps) {
    switch (props.type) {
        case 'success': return <div className="success">{props.message}</div>;
        case 'error': return <div className="error">{props.message} <button onClick={props.retry}>Retry</button></div>;
        case 'info': return <div className="info"><h3>{props.title}</h3><p>{props.body}</p></div>;
    }
}
```

---

## 16. Next.js Patterns

```tsx
// ── App Router (Next.js 13+, recommended) ────────────────────

// Server Component (default) — rendered on server, 0 JS sent
// app/page.tsx
export default async function Page() {
    const data = await fetch('https://api.example.com/data'); // Runs on server!
    const json = await data.json();
    return <div>{json.title}</div>;
}

// Client Component — needs interactivity
// app/counter.tsx
'use client';   // ← Must add this directive

import { useState } from 'react';
export default function Counter() {
    const [count, setCount] = useState(0);
    return <button onClick={() => setCount(c => c + 1)}>{count}</button>;
}

// Mix them: Server component renders client component
// app/page.tsx (server)
import Counter from './counter';  // Client component
export default async function Page() {
    const initialCount = await db.getCount();
    return (
        <div>
            <h1>Server rendered title</h1>
            <Counter initialCount={initialCount} />  {/* Client component */}
        </div>
    );
}

// Route handlers (API routes)
// app/api/users/route.ts
import { NextRequest, NextResponse } from 'next/server';

export async function GET(request: NextRequest) {
    const { searchParams } = new URL(request.url);
    const page = searchParams.get('page') || '1';
    const users = await db.getUsers(parseInt(page));
    return NextResponse.json(users);
}

export async function POST(request: NextRequest) {
    const body = await request.json();
    const user = await db.createUser(body);
    return NextResponse.json(user, { status: 201 });
}

// Server Actions — call server code from client
// app/actions.ts
'use server';
import { revalidatePath } from 'next/cache';

export async function createUser(formData: FormData) {
    const name = formData.get('name') as string;
    await db.createUser({ name });
    revalidatePath('/users');  // Invalidate cache
}

// Client component using server action
'use client';
import { createUser } from './actions';

export function CreateUserForm() {
    return (
        <form action={createUser}>
            <input name="name" required />
            <button type="submit">Create</button>
        </form>
    );
}

// Metadata
// app/layout.tsx
export const metadata = {
    title: 'My App',
    description: 'Welcome to My App',
    openGraph: { title: 'My App', images: ['/og-image.png'] },
};
```

---

## 17. Interview Q&A

**Q: How does React reconciliation work?**
> When state/props change, React creates a new virtual DOM tree. The diffing algorithm compares it to the previous tree: (1) Elements of different types get unmounted/remounted, (2) Same type → update attributes, (3) Lists use `key` prop to match elements across renders (key must be stable, unique per list). Only diffing changes are applied to the real DOM, minimizing expensive DOM writes.

**Q: What's the difference between useCallback and useMemo?**
> `useCallback(fn, deps)` returns a memoized **function** — same function reference until deps change. `useMemo(() => value, deps)` returns a memoized **value** — recomputes only when deps change. `useCallback(fn, deps)` is equivalent to `useMemo(() => fn, deps)`. Use for: passing stable function refs to `React.memo` children, expensive computation, hook dependencies that must be stable.

**Q: When to use useReducer vs useState?**
> `useState` for simple, independent state. `useReducer` when: state is an object with multiple sub-values, state transitions are complex, multiple actions affect same state (like loading/error/data in data fetching), or you want to centralize state logic. `useReducer` also makes it easier to test state transitions in isolation.

**Q: Explain React 18 concurrent features.**
> React 18 introduced an optional concurrent renderer. Key features: (1) `startTransition` — mark state updates as low priority (UI stays responsive), (2) `useDeferredValue` — defer expensive computations, (3) Automatic batching — multiple setState calls in async contexts are now batched (were not in React 17), (4) Suspense for data fetching (with compatible data libraries), (5) `useId` for stable SSR/client IDs.

**Q: Server Components vs Client Components?**
> **Server Components**: run on server only, can be async, access DB/files directly, 0 JS sent to client (smaller bundle), can't use hooks/browser APIs. **Client Components**: `'use client'` directive, run in browser, can use hooks/state/events. Best practice: default to Server Components, only use Client Components for interactivity. Compose: Server Component wraps Client Component (pass data as props).

**Q: How does React avoid prop drilling?**
> (1) **Context API** — share values without passing through intermediate components. (2) **State management** (Redux, Zustand) — global state accessible anywhere. (3) **Component composition** — pass components as `children` or render props instead of data. (4) **Component co-location** — move state closer to where it's used.


---

<!-- Merged unique sections from v2 -->

## JSX Rules

```jsx
// Must have ONE root element (or Fragment)
return (
    <>   {/* Fragment: <React.Fragment> or shorthand <> */}
        <h1>Title</h1>
        <p>Content</p>
    </>
);

// className (not class), htmlFor (not for)
<div className="container"><label htmlFor="name">Name</label></div>

// Self-closing tags must close
<img src="..." alt="..." />
<input type="text" />
<MyComponent />

// JavaScript expressions in {}
<p>{isLoggedIn ? "Hello!" : "Please log in"}</p>
<p>{count > 0 && <span>{count} items</span>}</p>

// Lists: always need key prop
items.map(item => <li key={item.id}>{item.name}</li>)

// Spread props
const props = { className: "foo", id: "bar" };
<div {...props} />

// Event handlers (camelCase)
<button onClick={handleClick} onChange={handleChange} onSubmit={handleSubmit} />
```

---

## Data Fetching Patterns

### React Query (TanStack Query)
```jsx
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';

// Fetch
const { data, isLoading, error, refetch } = useQuery({
    queryKey: ['users', userId],
    queryFn: () => fetch(`/api/users/${userId}`).then(r => r.json()),
    staleTime: 5 * 60 * 1000,   // 5 minutes
    gcTime: 10 * 60 * 1000,     // 10 minutes garbage collection
    retry: 3,
    enabled: !!userId,           // Only run when userId exists
});

// Mutate
const queryClient = useQueryClient();
const { mutate, isPending } = useMutation({
    mutationFn: (newUser) => fetch('/api/users', {
        method: 'POST',
        body: JSON.stringify(newUser)
    }).then(r => r.json()),
    onSuccess: () => {
        queryClient.invalidateQueries({ queryKey: ['users'] });  // Refetch list
    }
});
```

---
