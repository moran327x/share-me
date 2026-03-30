import React from 'react'

function SignUp() {


  return (
      <div className="SignUp">
          
          <h1>Sign Up</h1>
          
          <form className="sign-up-form">
             <label htmlFor='firstName'>First Name:</label>
              <input type='text' id='firstName' name='firstName' required />

              <label htmlFor='lastName'>Last Name:</label>    
              <input type='text' id='lastName' name='lastName' required />
              
              <label htmlFor="email">Email:</label>
              <input type="email" id="email" name="email" required />

              <label htmlFor='phone'>Phone:</label>
              <input type='tel' id='phone' name='phone' required />

              <label htmlFor="password">Password:</label>
              <input type="password" id="password" name="password" required />
              
            <button type="submit">Sign Up</button>
          </form>
      </div>
  )
}

export default SignUp