import { createClient } from '@supabase/supabase-js';
const supabaseUrl = import.meta.env.VITE_SUPABASE_URL || 'https://fjeqhqlmjagrknupgvyu.supabase.co';
const supabaseAnonKey = import.meta.env.VITE_SUPABASE_PUBLISHABLE_KEY || import.meta.env.VITE_SUPABASE_ANON_KEY || 'sb_publishable_gisDyt1z22eLMUwmK2Dvxg_azkS7Pte';
export const isSupabaseConfigured = Boolean(supabaseUrl.startsWith('https://') && !supabaseAnonKey.includes('placeholder') && (supabaseAnonKey.startsWith('sb_publishable_') || supabaseAnonKey.startsWith('eyJ')));
export const supabase = createClient(supabaseUrl, supabaseAnonKey, { auth: { persistSession: true, autoRefreshToken: true } });
export interface UserProfile { id:string; email:string; nom:string; prenom:string; telephone:string; adresse:string; ville:string; pays:string; createdAt:string; }
const PROFILE_STORAGE_KEY='benoli_user_profile_session';
export const getLocalProfile=():UserProfile|null=>{try{const data=localStorage.getItem(PROFILE_STORAGE_KEY);return data?JSON.parse(data):null}catch{return null}};
export const saveLocalProfile=(profile:UserProfile):void=>{try{localStorage.setItem(PROFILE_STORAGE_KEY,JSON.stringify(profile))}catch(e){console.error(e)}};
export const clearLocalProfile=():void=>{try{localStorage.removeItem(PROFILE_STORAGE_KEY)}catch{}};
