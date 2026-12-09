import { createContext, useContext, useEffect, useState } from "react";

const AuthContext = createContext(null);
const STORAGE_KEY = "medexpert.auth";

function readSession() {
  try {
    const stored = localStorage.getItem(STORAGE_KEY) || sessionStorage.getItem(STORAGE_KEY);
    return stored ? JSON.parse(stored) : null;
  } catch (error) {
    console.warn("Unable to read the local MedExpert session.", error);
    return null;
  }
}

function userFromIdentifier(identifier) {
  const isEmail = identifier.includes("@");
  const name = isEmail ? identifier.split("@")[0] : identifier;
  return {
    name: name.replace(/[._-]+/g, " ").trim().replace(/\b\w/g, (letter) => letter.toUpperCase()),
    email: isEmail ? identifier : "",
  };
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(readSession);

  useEffect(() => {
    try {
      localStorage.removeItem(STORAGE_KEY);
      sessionStorage.removeItem(STORAGE_KEY);
      if (user) {
        const storage = user.rememberMe ? localStorage : sessionStorage;
        storage.setItem(STORAGE_KEY, JSON.stringify(user));
      }
    } catch (error) {
      console.warn("Unable to persist the local MedExpert session.", error);
    }
  }, [user]);

  function signIn(identifierValue, password, rememberMe) {
    const identifier = identifierValue.trim();
    const emailValid = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(identifier);
    const usernameValid = /^[a-zA-Z0-9._-]{3,32}$/.test(identifier);

    if ((identifier.includes("@") && !emailValid) || (!identifier.includes("@") && !usernameValid)) {
      return { error: "Enter a valid email address or a username (3–32 letters, numbers, dots, dashes, or underscores)." };
    }
    if (password.length < 8) {
      return { error: "Your password must be at least 8 characters." };
    }

    setUser({ ...userFromIdentifier(identifier), rememberMe });
    return { error: "" };
  }

  function quickDemoAccess() {
    return signIn("demo@medexpert.local", "medexpert-demo", false);
  }

  function signOut() {
    setUser(null);
  }

  return (
    <AuthContext.Provider value={{ user, signIn, quickDemoAccess, signOut }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) throw new Error("useAuth must be used within AuthProvider");
  return context;
}
