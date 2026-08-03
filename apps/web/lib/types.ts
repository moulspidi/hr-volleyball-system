export type User = {id:number;email:string;full_name:string;role:string;is_active:boolean};
export type Team = {id:number;name:string;category:string;gender:string;club_id:number};
export type Player = {id:number;full_name:string;position:string;shirt_number:number|null;status:string;team_id:number};
export type Season = {id:number;name:string;starts_on:string;ends_on:string;is_active:boolean};
export type Dashboard = {clubs:number;teams:number;players:number;active_season:string|null;available_players:number};
