import React from 'react';
import ReactDOM from 'react-dom/client'; // allows us to hook our react application to our index.html
import App from './App'; // imports our App

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);