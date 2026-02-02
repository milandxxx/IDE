const {app,BrowserWindow}=require("electron");
app.whenReady().then(()=>{
  const w=new BrowserWindow({width:1200,height:800});
  w.loadFile("renderer/index.html");
});
