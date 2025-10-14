import React from 'react'
import {Logo, LogInSignUp} from '../../components'

import './navbar.css'

// BEM --> Block Element Modifier

export default function Navbar() {
    return (
        <nav className='navbar'>
            <Logo className='navbar-logo' />
            <ul className='navbar-menu'>
                <li className='navbar-item'><a href="#home">Home</a></li>
                <li className='navbar-item'><a href="#howitworks">How It Works</a></li>
                <li className='navbar-item'><a href="#features">Features</a></li>
                <li className='navbar-item'><a href="#about">About</a></li>
            </ul>
            <LogInSignUp className='navbar-actions' />
        </nav>
    )
}