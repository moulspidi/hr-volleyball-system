"use client";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { clearSession, currentUser } from "@/lib/auth";

const links=[[/dashboard/,"Dashboard","/dashboard"],[/teams/,"Equipos","/teams"],[/players/,"Jugadoras","/players"],[/seasons/,"Temporadas","/seasons"],[/settings/,"Configuración","/settings"]] as const;
export default function AppShell({children}:{children:React.ReactNode}){
 const pathname=usePathname(); const router=useRouter(); const [ready,setReady]=useState(false); const [user,setUser]=useState<any>(null);
 useEffect(()=>{const u=currentUser();if(!u){router.replace("/login");return}setUser(u);setReady(true)},[router]);
 if(!ready)return <div className="loading">Cargando VolleyOS…</div>;
 return <><div className="mobile-header"><b>Volley<span style={{color:"#9487ff"}}>OS</span></b><button className="button secondary" onClick={()=>{clearSession();router.push("/login")}}>Salir</button></div><div className="shell"><aside className="sidebar"><div className="brand">Volley<span>OS</span></div><nav className="nav">{links.map(([rx,label,href])=><Link className={rx.test(pathname)?"active":""} href={href} key={href}>{label}</Link>)}</nav><div style={{position:"absolute",bottom:24,left:24,right:24}}><div className="muted" style={{fontSize:12}}>{user?.full_name}</div><div style={{fontSize:12,marginTop:4}}>{user?.role}</div><button style={{marginTop:12,width:"100%"}} className="button secondary" onClick={()=>{clearSession();router.push("/login")}}>Cerrar sesión</button></div></aside><main className="main"><div className="mobile-nav">{links.map(([,label,href])=><Link href={href} key={href}>{label}</Link>)}</div>{children}</main></div></>
}
