# React.js — Interview Prep Cheatsheet

---

## 1. Core Concepts

React is a **declarative, component-based** JavaScript library for building UIs. The virtual DOM diffs changes and updates only what's necessary.

**Key Principles:**
- **Unidirectional data flow**: Data flows parent → child via props
- **Immutability**: Never mutate state directly
- **Component composition**: Build complex UIs from small, reusable components
- **Declarative**: Describe what UI should look like, React handles the how

---

## 2. Components

### Function Components (Modern Standard)
```jsx
// Basic component
const Greeting = ({ name, age }) => {
    return <h1>Hello, {name}! You are {age} years old.</h1>;
};

// With default props
const Button = ({ text = "Click me", onClick, disabled = false, variant = "primary" }) => (
    <button
        onClick={onClick}
        disabled={disabled}
        className={`btn btn-${variant}`}
    >
        {text}
    </button>
);

// Using children
const Card = ({ title, children }) => (
    <div className="card">
        <h2>{title}</h2>
        <div className="card-body">{children}</div>
    </div>
);

// Usage
<Card title="My Card">
    <p>This is the card content</p>
</Card>
```

### Class Components (Legacy, still important)
```jsx
class Counter extends React.Component {
    constructor(props) {
        super(props);
        this.state = { count: 0 };
    }

    increment = () => {
        this.setState(prev => ({ count: prev.count + 1 }));
    }

    componentDidMount() { /* runs after mount */ }
    componentDidUpdate(prevProps, prevState) { /* runs after update */ }
    componentWillUnmount() { /* cleanup */ }

    render() {
        return (
            <div>
                <p>{this.state.count}</p>
                <button onClick={this.increment}>+</button>
            </div>
        );
    }
}
```

---

## 3. Hooks

### useState
```jsx
import { useState } from 'react';

const Counter = () => {
    const [count, setCount] = useState(0);
    const [user, setUser] = useState({ name: '', email: '' });

    // Functional update (safe for derived state)
    const increment = () => setCount(prev => prev + 1);

    // Updating object state (spread to preserve other fields)
    const updateName = (name) => setUser(prev => ({ ...prev, name }));

    return <button onClick={increment}>{count}</button>;
};

// Lazy initial state (runs only once)
const [data, setData] = useState(() => JSON.parse(localStorage.getItem('data') || '[]'));
```

### useEffect
```jsx
import { useEffect } from 'react';

const UserProfile = ({ userId }) => {
    const [user, setUser] = useState(null);

    // Run after every render (no dependency array)
    useEffect(() => {
        document.title = 'My App';
    });

    // Run once on mount (empty array)
    useEffect(() => {
        console.log('Component mounted');
        return () => console.log('Component unmounted');  // Cleanup
    }, []);

    // Run when userId changes
    useEffect(() => {
        let cancelled = false;
        const fetchUser = async () => {
            const data = await fetch(`/api/users/${userId}`).then(r => r.json());
            if (!cancelled) setUser(data);
        };
        fetchUser();
        return () => { cancelled = true; };  // Cleanup: prevent state update after unmount
    }, [userId]);

    return user ? <div>{user.name}</div> : <div>Loading...</div>;
};
```

### useContext
```jsx
import { createContext, useContext, useState } from 'react';

// 1. Create context
const ThemeContext = createContext({ theme: 'light', toggleTheme: () => {} });

// 2. Provider (wraps app or section)
const ThemeProvider = ({ children }) => {
    const [theme, setTheme] = useState('light');
    const toggleTheme = () => setTheme(t => t === 'light' ? 'dark' : 'light');

    return (
        <ThemeContext.Provider value={{ theme, toggleTheme }}>
            {children}
        </ThemeContext.Provider>
    );
};

// 3. Consume context
const Header = () => {
    const { theme, toggleTheme } = useContext(ThemeContext);
    return <header className={theme}><button onClick={toggleTheme}>Toggle</button></header>;
};
```

### useReducer
```jsx
import { useReducer } from 'react';

const initialState = { count: 0, loading: false, error: null };

function reducer(state, action) {
    switch (action.type) {
        case 'increment':
            return { ...state, count: state.count + 1 };
        case 'decrement':
            return { ...state, count: state.count - 1 };
        case 'reset':
            return initialState;
        case 'set_loading':
            return { ...state, loading: action.payload };
        default:
            throw new Error(`Unknown action: ${action.type}`);
    }
}

const Counter = () => {
    const [state, dispatch] = useReducer(reducer, initialState);
    return (
        <div>
            <p>{state.count}</p>
            <button onClick={() => dispatch({ type: 'increment' })}>+</button>
            <button onClick={() => dispatch({ type: 'decrement' })}>-</button>
        </div>
    );
};
```

### useRef
```jsx
import { useRef, useEffect } from 'react';

const InputFocus = () => {
    const inputRef = useRef(null);
    const renderCount = useRef(0);  // Mutable value that doesn't trigger re-render

    useEffect(() => {
        inputRef.current.focus();  // DOM access
        renderCount.current++;
    });

    return <input ref={inputRef} />;
};

// Forwarding refs to child components
const FancyInput = React.forwardRef((props, ref) => (
    <input ref={ref} className="fancy" {...props} />
));
const parent = () => {
    const ref = useRef();
    return <FancyInput ref={ref} />;
};
```

### useMemo & useCallback
```jsx
import { useMemo, useCallback } from 'react';

const ExpensiveComponent = ({ items, filter, onItemClick }) => {
    // useMemo: memoize expensive computed value
    const filteredItems = useMemo(() => {
        console.log('Filtering...');
        return items.filter(item => item.includes(filter));
    }, [items, filter]);  // Recompute only when items or filter changes

    // useCallback: memoize function reference (for React.memo children)
    const handleClick = useCallback((id) => {
        onItemClick(id);
    }, [onItemClick]);  // Stable function reference

    return filteredItems.map(item => (
        <ItemComponent key={item.id} item={item} onClick={handleClick} />
    ));
};

// React.memo: prevent re-render if props unchanged
const ItemComponent = React.memo(({ item, onClick }) => {
    console.log('Item render:', item.id);
    return <div onClick={() => onClick(item.id)}>{item.name}</div>;
});
```

### Custom Hooks
```jsx
// Reusable logic extraction
const useFetch = (url) => {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const controller = new AbortController();
        setLoading(true);
        fetch(url, { signal: controller.signal })
            .then(r => r.json())
            .then(setData)
            .catch(err => {
                if (err.name !== 'AbortError') setError(err.message);
            })
            .finally(() => setLoading(false));
        return () => controller.abort();
    }, [url]);

    return { data, loading, error };
};

// Usage
const UserList = () => {
    const { data, loading, error } = useFetch('/api/users');
    if (loading) return <Spinner />;
    if (error) return <ErrorMsg message={error} />;
    return data?.map(u => <UserCard key={u.id} user={u} />);
};

// Other useful custom hooks
const useLocalStorage = (key, initialValue) => { ... };
const useDebounce = (value, delay) => { ... };
const useWindowSize = () => { ... };
const usePrevious = (value) => { ... };
const useOnClickOutside = (ref, handler) => { ... };
```

---

## 4. JSX Rules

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

## 5. State Management

### Lifting State Up
```jsx
// When siblings need shared state, lift to common parent
const Parent = () => {
    const [value, setValue] = useState('');
    return (
        <>
            <Input value={value} onChange={setValue} />
            <Display value={value} />
        </>
    );
};
```

### Context API Pattern
Best for: Theme, auth, language/locale (low-frequency updates).
Not ideal for: High-frequency updates (causes re-renders of all consumers).

### Zustand (Lightweight State Library)
```jsx
import { create } from 'zustand';

const useStore = create((set, get) => ({
    count: 0,
    user: null,
    increment: () => set(state => ({ count: state.count + 1 })),
    fetchUser: async (id) => {
        const user = await fetch(`/api/users/${id}`).then(r => r.json());
        set({ user });
    }
}));

const Counter = () => {
    const count = useStore(state => state.count);        // Selective subscription
    const increment = useStore(state => state.increment);
    return <button onClick={increment}>{count}</button>;
};
```

### Redux Toolkit (RTK)
```jsx
import { createSlice, configureStore } from '@reduxjs/toolkit';
import { createAsyncThunk } from '@reduxjs/toolkit';

// Thunk for async
export const fetchUsers = createAsyncThunk('users/fetchAll', async () => {
    return fetch('/api/users').then(r => r.json());
});

// Slice
const usersSlice = createSlice({
    name: 'users',
    initialState: { list: [], loading: false, error: null },
    reducers: {
        addUser: (state, action) => {
            state.list.push(action.payload);  // Immer allows "mutation"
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
                state.error = action.error.message;
            });
    }
});

export const { addUser } = usersSlice.actions;

// Store
const store = configureStore({ reducer: { users: usersSlice.reducer } });

// Component
import { useSelector, useDispatch } from 'react-redux';
const Users = () => {
    const users = useSelector(state => state.users.list);
    const dispatch = useDispatch();
    useEffect(() => { dispatch(fetchUsers()); }, [dispatch]);
    return users.map(u => <div key={u.id}>{u.name}</div>);
};
```

---

## 6. React Router v6

```jsx
import { BrowserRouter, Routes, Route, Link, NavLink,
         useNavigate, useParams, useLocation, Outlet } from 'react-router-dom';

// App wrapper
<BrowserRouter>
    <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/users" element={<UsersLayout />}>
            <Route index element={<UserList />} />
            <Route path=":id" element={<UserDetail />} />
            <Route path=":id/edit" element={<UserEdit />} />
        </Route>
        <Route path="/login" element={<Login />} />
        <Route path="*" element={<NotFound />} />
    </Routes>
</BrowserRouter>

// Nested layout with Outlet
const UsersLayout = () => (
    <div>
        <nav><Link to="/users">All Users</Link></nav>
        <Outlet />   {/* Child routes render here */}
    </div>
);

// Hooks
const UserDetail = () => {
    const { id } = useParams();          // URL params
    const navigate = useNavigate();      // Programmatic navigation
    const location = useLocation();      // Current URL info
    const [searchParams] = useSearchParams();  // Query params

    const handleBack = () => navigate(-1);  // Go back
    const goHome = () => navigate('/', { replace: true });

    return <div>User {id}</div>;
};

// Protected route
const ProtectedRoute = ({ children }) => {
    const isAuthenticated = useAuth();
    return isAuthenticated ? children : <Navigate to="/login" replace />;
};
```

---

## 7. Performance Optimization

```jsx
// 1. React.memo - skip re-render if props unchanged
const MemoizedChild = React.memo(ChildComponent);

// 2. useMemo - memoize expensive computations
const sorted = useMemo(() => [...data].sort(), [data]);

// 3. useCallback - stable function references for memo'd children
const handler = useCallback(() => { ... }, [deps]);

// 4. Code splitting with lazy loading
const LazyComponent = React.lazy(() => import('./HeavyComponent'));

const App = () => (
    <Suspense fallback={<Spinner />}>
        <LazyComponent />
    </Suspense>
);

// 5. Virtual lists for large datasets
import { FixedSizeList } from 'react-window';
<FixedSizeList height={600} itemCount={10000} itemSize={50} width={300}>
    {({ index, style }) => <div style={style}>{items[index].name}</div>}
</FixedSizeList>

// 6. Avoid anonymous functions/objects in JSX (creates new reference every render)
// BAD:
<Component onClick={() => handleClick(id)} style={{ color: 'red' }} />
// BETTER:
const handleItemClick = useCallback(() => handleClick(id), [id, handleClick]);
const itemStyle = useMemo(() => ({ color: 'red' }), []);
<Component onClick={handleItemClick} style={itemStyle} />

// 7. Key prop — never use index as key for dynamic lists
// BAD: items.map((item, index) => <div key={index}>)
// GOOD: items.map(item => <div key={item.id}>)
```

---

## 8. Error Boundaries

```jsx
class ErrorBoundary extends React.Component {
    constructor(props) {
        super(props);
        this.state = { hasError: false, error: null };
    }

    static getDerivedStateFromError(error) {
        return { hasError: true, error };
    }

    componentDidCatch(error, info) {
        console.error('Error caught:', error, info.componentStack);
        // Log to error service: Sentry, etc.
    }

    render() {
        if (this.state.hasError) {
            return this.props.fallback || <h2>Something went wrong.</h2>;
        }
        return this.props.children;
    }
}

// Usage
<ErrorBoundary fallback={<ErrorPage />}>
    <MyComponent />
</ErrorBoundary>
```

---

## 9. Data Fetching Patterns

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

## 10. Common Interview Questions

**Q: What is the virtual DOM and how does reconciliation work?**
A: React keeps a virtual representation of the DOM. On state change, React creates a new virtual DOM tree, diffs it with the previous one (reconciliation), and applies only the minimal real DOM updates. The diffing algorithm assumes same-type elements produce similar subtrees and uses keys to track list items.

**Q: What is the difference between state and props?**
A: Props are immutable inputs passed from parent to child. State is mutable local data managed within a component. State changes trigger re-renders.

**Q: When would you use useReducer over useState?**
A: When state logic is complex (multiple sub-values), when next state depends on previous, or when multiple state values need to update together. Easier to test and trace state transitions.

**Q: What causes unnecessary re-renders and how do you prevent them?**
A: New object/array/function references in props (use useMemo/useCallback). Parent re-rendering (use React.memo). Broad context updates (split contexts, memoize values). Fix with: memoization, component splitting, state colocation.

**Q: What is prop drilling and solutions?**
A: Passing props through many layers just to reach a deep child. Solutions: Context API, Zustand/Redux, component composition (pass components as props).

**Q: Explain the rules of hooks.**
A: Only call hooks at the top level (not inside conditions/loops/nested functions). Only call hooks from React functions (components or custom hooks). This ensures hook state is consistent across renders.

**Q: What is the difference between useEffect cleanup and componentWillUnmount?**
A: useEffect cleanup runs before the next effect execution AND on unmount. In class components, `componentWillUnmount` only runs on unmount. Effect cleanup is critical for subscriptions, timers, and aborting fetch requests.
