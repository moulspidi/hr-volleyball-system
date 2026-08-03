"use client";
const ACCESS="volleyos_access"; const REFRESH="volleyos_refresh"; const USER="volleyos_user";
export function saveSession(data:{access_token:string;refresh_token:string;user:unknown}){localStorage.setItem(ACCESS,data.access_token);localStorage.setItem(REFRESH,data.refresh_token);localStorage.setItem(USER,JSON.stringify(data.user));}
export function accessToken(){return typeof window==="undefined"?null:localStorage.getItem(ACCESS)}
export function currentUser(){if(typeof window==="undefined")return null;try{return JSON.parse(localStorage.getItem(USER)||"null")}catch{return null}}
export function clearSession(){localStorage.removeItem(ACCESS);localStorage.removeItem(REFRESH);localStorage.removeItem(USER)}
