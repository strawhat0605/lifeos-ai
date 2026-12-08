export type Language = 'en'|'hi'|'mr'|'de'|'es'|'fr'|'ja'|'zh';
const labels:Record<Language,Record<string,string>>={
en:{title:'Your personal command center',tasks:'Tasks',add:'Add task',placeholder:'What needs your attention?',empty:'No tasks yet. Add your first task.'},
hi:{title:'आपका व्यक्तिगत कमांड सेंटर',tasks:'कार्य',add:'कार्य जोड़ें',placeholder:'किस काम पर ध्यान देना है?',empty:'अभी कोई कार्य नहीं है।'},
mr:{title:'तुमचे वैयक्तिक कमांड सेंटर',tasks:'कामे',add:'काम जोडा',placeholder:'कशाकडे लक्ष द्यायचे आहे?',empty:'अजून कोणतेही काम नाही.'},
de:{title:'Deine persönliche Zentrale',tasks:'Aufgaben',add:'Aufgabe hinzufügen',placeholder:'Was steht an?',empty:'Noch keine Aufgaben.'},
es:{title:'Tu centro de organización personal',tasks:'Tareas',add:'Añadir tarea',placeholder:'¿Qué necesitas hacer?',empty:'Todavía no hay tareas.'},
fr:{title:'Votre espace personnel',tasks:'Tâches',add:'Ajouter une tâche',placeholder:'Que faut-il faire ?',empty:'Aucune tâche pour le moment.'},
ja:{title:'あなたのパーソナルハブ',tasks:'タスク',add:'タスクを追加',placeholder:'何をする必要がありますか？',empty:'タスクはまだありません。'},
zh:{title:'你的个人管理中心',tasks:'任务',add:'添加任务',placeholder:'有什么需要处理？',empty:'还没有任务。'}
};
export function translate(lang:Language,key:string):string{return labels[lang]?.[key]??labels.en[key]??key;}
