# Question about merging our daily digest script somehow with the drafts java script. send info to the note in drafts that we schedule with cron.
okay and quick question, i have a drafts action that creates a daily note for me in the drafts app. here is the code: 

```javascript
var bjTitle = "# Journal for " + Date.today().toString("yyyy-MM-dd");
var tag = "journal";

var drafts = Draft.query(bjTitle, "all", [tag]);

if (drafts.length > 1) {
	app.displayErrorMessage(drafts.length + " drafts have title '" + bjTitle + "'");
   context.fail();
}
else if (drafts.length == 0) {
	var ourDraft = Draft.create();
	ourDraft.content = bjTitle + "\n\n";
	ourDraft.addTag(tag);
	ourDraft.update();
	app.displayInfoMessage("Created a new journal: " + bjTitle);
}
else {
	var ourDraft = drafts[0];
}

editor.load(ourDraft);
```

i know that this is javascript (i may be interested in learning it as well if it could be useful for me) and we are writing our modules in python and currently have a [main.py](http://main.py) that sends the game status information to a new note in drafts. is there anyway to combine them so that the content goes to the note that this script makes in drafts? additionally can i alter this script to make it automatically make a note for me each morning (because remember i plan to use cron to automate the daily-digest scripts)

--------
okay I’ve changed my mind. first things first, my Cardinals info gets appended to a NEW note in Drafts. I want to append it to my Drafts note that is made with the drafts daily note action (above) 






