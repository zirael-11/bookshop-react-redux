import * as bootstrap from 'bootstrap';
import { createRoot } from 'react-dom/client';
import App from "./App";
import { BrowserRouter } from 'react-router';
import { Provider } from 'react-redux';
import React from 'react';
import store from './store';


const root = createRoot(document.getElementById('root'));
root.render(
    <React.StrictMode>
        <BrowserRouter>
            <Provider store={store}>
                <App />
            </Provider>    
        </BrowserRouter>
    </React.StrictMode>    
);