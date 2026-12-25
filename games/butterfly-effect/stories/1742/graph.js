BE.addStory({id:'1742', number:1, version:1, start:'station', cover:'assets/1742/coast.webp', minutes:'8–12', defaultLanguage:'tr', clues:['keeper','engineer'], nodes:{
  station:{time:'14:10',image:'assets/1742/station.webp',choices:[{id:'answer',to:'cafe'},{id:'ignore',to:'home'},{id:'remember',to:'secretCall',requires:['keeper','engineer']}]},
  cafe:{time:'14:30',image:'assets/1742/coast.webp',choices:[{id:'warn',to:'warning'},{id:'investigate',to:'archive'}]},
  home:{time:'14:40',image:'assets/1742/home.webp',choices:[{id:'study',to:'study'},{id:'lighthouse',to:'late'}]},
  warning:{time:'15:30',image:'assets/1742/harbor.webp',choices:[{id:'help',to:'e1'},{id:'record',to:'e2'}]},
  archive:{time:'15:30',image:'assets/1742/lighthouse.webp',grants:['keeper'],choices:[{id:'disclose',to:'e3'},{id:'withhold',to:'e4'}]},
  study:{time:'15:30',image:'assets/1742/letter.webp',grants:['engineer'],choices:[{id:'contact',to:'e5'},{id:'letter',to:'e6'}]},
  late:{time:'16:50',image:'assets/1742/lighthouse.webp',choices:[{id:'call',to:'e7'},{id:'leave',to:'e8'}]},
  secretCall:{time:'14:11',image:'assets/1742/station.webp',secret:true,choices:[{id:'continue',to:'secretArchive'}]},
  secretArchive:{time:'15:15',image:'assets/1742/lighthouse.webp',secret:true,choices:[{id:'continue',to:'e9'}]},
  e1:{time:'17:42',image:'assets/1742/harbor.webp',ending:1}, e2:{time:'17:42',image:'assets/1742/home.webp',ending:2}, e3:{time:'17:42',image:'assets/1742/lighthouse.webp',ending:3}, e4:{time:'17:42',image:'assets/1742/letter.webp',ending:4}, e5:{time:'17:42',image:'assets/1742/lighthouse.webp',ending:5}, e6:{time:'17:42',image:'assets/1742/coast.webp',ending:6}, e7:{time:'17:42',image:'assets/1742/swing.webp',ending:7}, e8:{time:'17:42',image:'assets/1742/night.webp',ending:8}, e9:{time:'17:43',image:'assets/1742/sailboat.webp',ending:9,secret:true}
}});
