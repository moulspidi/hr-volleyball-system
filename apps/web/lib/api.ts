import { accessToken, clearSession } from "./auth";
const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
export async function api<T>(path:string, options:RequestInit={}):Promise<T>{
  const headers = new Headers(options.headers); headers.set("Content-Type","application/json");
  const token=accessToken(); if(token)headers.set("Authorization",`Bearer ${token}`);
  const response=await fetch(`${API}${path}`,{...options,headers,cache:"no-store"});
  if(response.status===401){clearSession(); if(typeof window!=="undefined")window.location.href="/login"; throw new Error("Sesión caducada");}
  if(!response.ok){let message="Error de API";try{const body=await response.json();message=body.detail||message}catch{}throw new Error(message)}
  if(response.status===204)return undefined as T;
  return response.json() as Promise<T>;
}
