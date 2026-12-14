import { useEffect, useState } from 'react';
export function useStoredState<T>(key:string,initial:T){
 const [value,setValue]=useState<T>(()=>{try{const raw=localStorage.getItem(key);if(raw!==null){const parsed:unknown=JSON.parse(raw);if(typeof parsed===typeof initial)return parsed as T;}}catch{}return initial;});
 useEffect(()=>{try{localStorage.setItem(key,JSON.stringify(value));}catch{}},[key,value]);
 return [value,setValue] as const;
}
