/* Story graphs and translations register independently. Stable IDs are never translated. */
window.BE = (() => {
  const languages = {}, stories = {}, translations = {};
  return { languages, stories, translations,
    addLanguage(code, name, strings, dir='ltr') { languages[code] = {name, strings, dir}; },
    addStory(graph) { if(stories[graph.id]) throw Error('Duplicate story: '+graph.id); stories[graph.id] = graph; },
    addText(id, lang, text) { (translations[id] ||= {})[lang] = text; }
  };
})();
