# Lecture 10 transcript

IT 5402 / IT 5422 Semantic Web and Ontological Engineering  
Lecturer: Thushari Silva  ·  Recorded 2026-08-22  ·  Duration 2h 04m  

Auto-transcribed from the lecture recording. Technical terms may be misspelled (e.g. Protégé as “prodigy”, SPARQL as “sparkle”, OWL as “all”). See `Lecture_10_Notes.md` for a cleaned study summary.

### 00:00:00–00:01:12

We will start today's session. So actually there is the last session of the semester. Okay. So afterwards you will be examinations. You will be moving forward to next semester. Right. So my plan for today's lecture is like discuss some components which are left and then discuss the past paper. So you will be able to see, but the nature of the questions are coming. So but your paper is not. I haven't prepared yet to be honest. Right. Therefore don't expect the same question as it is in your final exams. So they don't copy and paste from that. But study the level of questions that you will be able to see during the examination. Right. Then our exams have been scheduled. It's in September I guess. Right. The first week in September. So you should be able to answer very well.

### 00:01:12–00:02:53

Right. Yeah. Let me share this one.

### 00:02:53–00:04:03

All right. Now what we have learned, we use strategy to model few concepts. Right. And we learned about the concept. Right. So we group them as classes and we map these classes to another class instances. So then we found the concept of relation. Right. And also there will be multiple composite concepts. So we also learned about the axioms. And also we wanted to make sure that there are certain restrictions. Right. So that's what we did with british. And then now you know that how to develop an ontology which will be using, which will be storing your knowledge base. So that is also called a knowledge base. So rules are pretty much advanced. Simple expert systems. There are rules are very straightforward, if this and then.

### 00:04:03–00:05:14

But in ontology, the knowledge models that you generate are somewhat high level of semantics expressivity. Right. So, so you define the properties like the functional properties and symmetric and then transitive. So based on that they could generate the related other connections. Right. So identifying one. R So you also learn that how did we classify existing the margarita pizza and then America and hot pizza like whether they are vegetarian or whether they are cheesy. Right. So we did not write any rules there. We wrote sort of, axs, right. Constraints. Yeah. Somewhat similar to rule, but not in the format of if and else. Right. So not very straightforward, but these are very logical connections. Okay. So that way you in with your knowledge base and semantic similarities. So that ontology will be very helpful for you to solve the problem of semantic mapping, R R

### 00:05:14–00:06:29

. Right. So that is very useful technology. So you might have heard about in an LP. You need to achieve the certain. Level of semantic expressivity. But the existing mechanism like measuring word to word similarities, right. Using the F. I. D. Foco sense similarities like used in this and a libraries. So these are very fundamental. You saw that what is meant by the semantic level similarity in terms of exact keyword matching. Right. So if you want your intelligent systems to behave like more intelligent. Identifying whether like my original question, Jack, is an animal is an animal or car. Right. So in that concept. So you may map Jaguar to Jaguar. So there is some keyword level. They will be seeing as similar terms, but no relationship with the classes. But if you define their relationship with the class and provide certain car models. Right. So then definitely that particular. Cup will be recognized as a vehicle, not as animals.

### 00:06:29–00:07:40

Right. So that way you can. Right. You're asked to do modeling for another domain that basically brings you the idea like you could do it for many domain. Right. Any domain you will be interested in. So you have that skill. If you have followed my lectures. It to say right. And every day if you are at it. Right. If not, please contact one of your colleagues. K. Bajmet and then ask what should be done and what should be done. And how it can be done. Right. So as I mentioned your assignment because I forget it. I'll tell you. So it's like we don't need to comment.

### 00:07:40–00:08:50

You demonstrate it. Right. So you upload a kind of video and that video can demonstrate how your system works. They are explain your ontology and then you describe what ontology concepts you have added and what are the properties subject properties data type properties instances and axioms and define classes primitive classes. Right. So everything. Okay. For a particular domain and then give me like what compete and seek questions. Will they be able to answer. Right. So that means what sort of knowledge they could carry on. Those are the answers for the reflective or the competitive questions you present your ontology domain. What does it cover and then what questions will it answer. And at the same time what would be the expected outcome. Right. And that's a shorter video which is in three minutes time. Make it short and nice. Right. In addition to that you had to upload your working ontology.

### 00:08:50–00:09:48

I will go through it too. Right. And also the video. That's it. Right. So but if you think like that you should write. A few concepts on slides so not very detailed one but just to tell me what your domain is and what comes up. You have identified and what are this and write how the sequel queries work. Right. So I told you we got the sparkle before and put the sparkle onto the same window and then you will be able to free execute. Queries over your ontology base and you can save it everything right in our file or triples. But you may pump it into a front end. Right. So we are using as I told you like either Java using Java programming language or so called Python. Right.

### 00:09:48–00:11:01

They're using any one of them. You can connect your back and roll base knowledge base rights with the front end systems. So easily your system now integrate these knowledge rules and then which are very quiet primitive and also quite rich of a high semantic expressivity. Right. So therefore you can give kind of intelligent and surprising our port not like retrieving everything from the database and display. Right. So those R2 extremes that you could talk about and highlight all your features and make three minutes video and prepare if necessary prepared slides. But I need to see your ontology derived. Right. OK. That's my expectation. So you have a week before the examination right end of this month you can do it right within next week you finish it off and then you study for the examination. I know you guys are having a lot of responsibilities responsibilities.

### 00:11:01–00:12:08

Right. So you need to dedicate few levels for this. And during that hour you need to make sure that you pass this model. OK. So if anyone have missed like they are going to do some other things during next week I'm not sure about your plan. But before you attend to that commitment finish this one. So then there will be no pending birth. So you can smoothly go for the graduation. If other things are filled in this schedule. So probably the worst case. So you will be see a graduation. So we don't expect that from you. How? Catch the bus. Right. So even not be perfect. Right. So but at least try to do that. So the minimum requirement I also gave you like using the same the prodigy tool. I demonstrated how it could be used and what to do. And the similar thing can be done for a different time. Right.

### 00:12:08–00:13:13

And write a query and give me that file. So that's done. Right. So that's the minimum level I expect. And the others who go higher. Right. And the bonus marks. Right. Those are bonus. Right. So you know without bonus even you can survive. Right. So bonus will be something that you could do more. Right. Right. So those are my assignment guidelines. Right. So please remember that. And upload your videos. Right. So those are for the next upcoming days. Now today we will focus on where we will be using these antologics. Right. And the owl web antology language. So we wrote the language but we did not write it by itself. But somebody else's okay did the job for us. Therefore we are now use it. Right.

### 00:13:13–00:14:16

We are now going to use it. And in that format so we do have concepts in all the antology language. Right. Let's say about it too. And before that we will be talking about the application of antologies. So the first application is to represent the knowledge wherever it is to be used. Right. Knowledge representation. Right.

### 00:14:16–00:15:11

So what sort of. Idea will you be getting. But we did with the piece antology. There is also a way to represent the concepts or knowledge about pizza. Right. So you may develop a real one and then you may restrict over the calorie level. We also saw that spicy level. And you also saw that. And you may recommend these are very good back end knowledge for better business models. Right. So businesses are working on recommending certain items. So if the. And then other associations even banking. Right. So you might be working for different companies and everywhere like in your business. So you are promoting your business. You are recommending certain certain packages for different people. Right.

### 00:15:11–00:16:06

So it's very important to remember that. That's for different people. Right. So especially when we work with. Like. Those are we are not very much into this specific company but we are dealing with multiple people and they are like telecommunication industries. So they are recommending their packages. Right. So connections. Yes. For different users. And also sometimes we will be able to see that. When comes to the banking. So they are also recommending investment plan and then we are recommending bank cards credit cards. Right. Long schemes. So different things. Right. So when it comes to the agriculture. So it is different education. Right. You are promoting like especially if you are coming from private institutions. So they are promoting the other programs to the students. Right.

### 00:16:06–00:17:16

So you might model. These scenarios. Right. See not. And then they will be able to find the back end. What would be the most suitable course degree program for. Coming from. Art streams who are very good at. Painting and then all these artistic skills. Right. So are they going to be trained as data scientists. So quite challenging. And they're going to be trained as. You are you exchange engineers. So that is pretty much aligning with their interest fashion talents. Right. So nice. Design so they could make. Rather developing those skills. Right. So as. So called data engineers of 10. And yes quite great tricky for them. You have also experienced. And they are not much into these. Technology because their talents relying on the. Painting and then color matching and then designing ideas.

### 00:17:16–00:18:11

Right. So that is what they are very good at. For those skills are pretty much needed in this IT industry computing industry. Right. In a era like how to design these systems pretty. Advanced. Right. So then you might recommend you might suggest. Right. So the for this thought of skills. Right. So if she or he has one many words right. So as a kind of a spainter best writer best creator innovator. Right. So then pretty much. Aligned with interest and capabilities to a degree like more focus on this. Your engineering not as this field. The technical guy. Right. So that way you mean for new mapping for these students. So it's applicable for every industry. Right.

### 00:18:11–00:19:08

So if they're coming from banking this in theory and other industries. Right. So that's the same theory. So then this will help you to model the knowledge behind these scenes. Right. So pretty much semantically rich. Like we know we understand our mappings are pretty high. Right. So we don't have to tell you don't. You know for an example if I say I am wearing a glass. Right. So my glasses. Right. So I'm not good now. So I can't see well then you know what sort of glasses I'm referring to. The glasses I used for C. It's not a water glass I'm referring but the glass glass the same keyword mapping. Right. So your existing methods even LLMs. Right.

### 00:19:08–00:20:16

So quite behind of identifying that one by only looking at one term. So they need to have the chunks. Talkins you called and then list of tokens and in particular domain. So that's how the understanding can be shared. Right. So the same theory here. So you model your domain knowledge using these sort of concepts like ontology. Right. You can get pretty amazing output. And another representation is that the semantic annotation. Right. So if you are using a vocabulary or the corpus for your data. If you use an ontology instead of list of words. Right. So then that will really be helpful for you to get the meaning of those terms. Not as a vocabulary itself which cannot be used to infer a knowledge or infer meanings automatically. Right.

### 00:20:16–00:21:12

So that is a nice way to blend with your the machine learning deep learning sort of the data that you are using for training models and they are learning by only looking at the numbers and features. Right. So these natural machine learning and deep learning models are not capable of identifying meaning of any of these features. So how do they connect with each other. So they don't know the background knowledge. They only know about the data and their values and how to map and fit into which function basically. That's what they are looking at. Right. So what's the probability of belonging to this. So they are guessing. Right. You know when comes to the probability even LLM is guessing. Right. So it could guess better. That's the power. Right.

### 00:21:12–00:22:10

It could guess better. You can also guess but most of the time with the knowledge you have you know guessing is totally depending on how much knowledgeable you are. If you are knowledgeable about that particular domain you can guess better. And even though you don't know the answer you may relate some concepts and you may guess and ask. So your guessing will be better. So that means we do have a better ability with a probability. Right. If you have a high probability you know LLM pick that one as the best matching. Right. So LLM is also generating sort of probability values. So these probabilities are the guessing power. Right. If you could give 0.9 probability that means there is a high chance 90 percent. Right.

### 00:22:10–00:23:06

Chance of belonging to that. So high probability will be chosen as the best matching text. Right. So that's what LLM is doing. Large language model. And this guessing would be improved with the back end ontology. Right. So it has this corpus. Corpus is now connected with concepts. Right. What instances, what relations they will have. And therefore this guessing, this probability can further be enriched with the back end knowledge. Right. That is where SLM is coming small language model. Right. So they power this logging language model's guessing ability with the knowledge in it. Not all knowledge is fed into that specific domain but the domain knowledge is embedded. Right.

### 00:23:06–00:24:17

So SLM can nicely be taken and improved with this ontology where you use a drag, retrieval, augmented, generated, generate the ontology knowledge of inferences, name one and process through language models your guessing will be higher. Right. So that way you may integrate this language model with the knowledge base. Okay. Swantic knowledge. And then you will be able to improve your intelligent systems. Right. So that is one application that we have considered in ontology. And the other hand, you remember these language models. Right. So machine learning. And they are lack of explainability. Right. So they cannot explain well how the output came. Now you might say that why we don't have, why we have certain techniques like SHAP and LIME, REDCAM. Okay. You may call them but they are just

### 00:24:17–00:25:21

what they are doing. If you look in deeper. Right. So these SHAP and try to map the character features or the features values to the output and say okay because of these values are high, I map higher value the higher with the higher contribution. Okay. So that is why the SHAP gives you LIME. It gives you like when you get one feature. Right. And on one instance, okay, how it could be contributed to the output. Right. So that is the number game. It's not a knowledge game. It's this number game SHAP LIME they provide. Okay. So they are playing with numbers and say because of these, these features, I got this feature. This connection. Right. So but that is still not the knowledge it represent or not the understanding it demonstrate and not the proper explanation. Right.

### 00:25:21–00:26:19

To explain to certain extent. True but it is not. But it is. So for an example, let's say I'm asking you a question. And you gave me answers. Right. And then I wanted to know that whether you have given the answer based on your understanding or whether you have taken it because you don't have any understanding about that concept. Right. So when if you can explain properly why did you arrive at your answer. So then I know that you know how it has been derived. But if you do not explain so it's basically because of you cannot explain. You don't know. Right. Not by looking at the numbers but you don't know the fundamental theory and knowledge behind that concept. So that is explainability. Right.

### 00:26:19–00:27:19

So model even if it maps the price is high. Okay. Sorry. My mouse. Price is now affected the house age. The age is high. The price is low. The very fresh like newly built home. If you have newly built home the price is quite high. And if you say I have 10 year old house. Oh the price is lower. You cannot give the same house. Right. Same house same location. Right. The prices are quite low. The prices are quite different. And with the age it is decreasing. Right.

### 00:27:19–00:28:24

So you know that the real estimators and then valuation when you take a valuation and then it is clear that if it's an old house so there's someone do not care about the value of the house they care about the value of the land only. Right. So the normal thing we do have. Right. So but if it is a somewhat lower and the prices are high. Okay. So that can also be visible from the day right. So right. When it is high the price is high. It has a big compass or it is high price is low. So it has a kind of good relationship with the price. And that can also be seen from the data. The chef is also looking only at that. Right. And why the age is impacting or age influencing price is not explained. Why. Right.

### 00:28:24–00:29:26

But it says because age is high. Right. It's low. There is the pattern I observe from the data and that is what I'm giving you. That is what machine learning shop says. But you don't need some data understanding about that. What happens to the age and price. So what is this exact relationship. Okay. So you know that when time passes the strength of these cement and all other things will be decreasing and therefore the strength and you can explain if you are coming from civil engineering better than me. Right. And the composition and all that. That is what we are using. Maybe we use a lot of timber. Right. Dose and timbers with the time it depreciates. Right.

### 00:29:26–00:30:26

So it will not be in the same quality. The quality will be gone. The colors will be faded. And now there are some little problem with these wooden. Right. When time passes and because of that the house is not in good standard as before. Right. So you can explain further why the house age is reflecting the price decreases. Right. So that information can be stored in an ontology so that explanation will be much bigger and more related. Right. Not just telling by only looking at the data. Okay. So that is another use of these ontology for the semantic annotation knowledge representation. Right. And supporting the explainability in AI models. Right. So those are pretty much very useful cases where ontologies can be applied. Right.

### 00:30:26–00:31:29

So now we do have knowledge graphs for the NLP. They say that the industries are telling that it's easy to construct the knowledge graph rather than constructing a knowledge base like ontology. Yeah. But easyness you have a trade off. Right. Easy to create something workable or taking not that much but sometime and creating the best solution. So which one you could compromise. Okay. Think, think about it with your deadline and the project timeline everything. But you better provide the high level of intelligence not something that you could easily develop and cut the cost. Right. If you provide the better solution that will last for long. Okay. Those are certain use of these ontologies. Now you will realize that how good this content are. Right.

### 00:31:29–00:32:37

Because you could improve your intelligence systems in the best tone. Right. So these are some practical applications so they have developed the SUGA and that is semantic web search. Now we do have document search engine like Google. And similar to that they have developed the semantic web search not the Google but SUGA. Right. And it searches concepts using 10,000 ontologies. Right. So that is defined by the universal defined by the university in America. Right. UCS University in America. So they developed this SUGA the semantic web search. Right. So it gives you the information which are semantically rich. For an example if you search the animal right Google tries to map what are the similar terms to any amount similarities. But this is described through the animal survey does it connect what they could do. Right.

### 00:32:37–00:33:33

So what are the instances are there. So that's about the definitions and semantics about these concepts. Right. So you may search this one SUGA and it's a search engine you can use it. Right. And at the back end there are more than 10,000 ontologies. A lot of ontologies are working because the concept that they are going to search will be very different. Okay. So then even if you are using this single language processing you know natural language processing is very interesting. But the many developments are happening in English. Right. Giving commands and then getting answers in English is very easy. But real challenge come. Right. When it is used for single out Tamil languages. Right.

### 00:33:33–00:34:45

So then there are NLP the development even in Sri Lanka is very limited. So that is one of the domain area you could work with. Okay. When it comes to the concept level mapping. Right. So which is very much relevant to the Sri Lankan community. Okay. So few people will deal with English but majority deals with Sinhala. Right. If you develop some applications for the government officers especially where they deal with this form filling and other things. So all the forms sign Sinhala. Right. So most of the forms I might say most of not all. Right. So then people are because the mother tongue is Sinhala. Right. So certain companies accept it is very international level company or having foreign clients and then things are happening in English. But government real government local authorities. So they still work in Sinhala. So Sinhala is a kind of

### 00:34:45–00:35:49

useful language for them and they need a certain application developed in Sinhala. Right. Language processing. So but it is in Sinhala. So there is a great demand for that even though we go up together and play with different systems and tools development for the Americans. Right. So it is high time to focus on our community and do something for them. Right. So that is the way like you could give back to the free education. Right. I am assuming all of you are from the government universities except for you. So especially if you are from government university the people in Sri Lanka paid for your studies. Right. So that is a big responsibility from your end. Not to like do many things but just simple thing. At least all of you applications so they will look into it and they might ease their daily activities in this field. Right.

### 00:35:49–00:36:46

So that is what at least we could do as kind of gratitude. Okay. Right. So just few ideas wanted to think about like when you do assignments greatly think about what I said. Right. I prefer seeing some sort of localized application. Right. Rather developing things for USA. Okay. I don't mind if you develop something but those are very common. Okay. You cannot find your innovation and then your niche there. Right. But prefer. I prefer if you could focus on Sri Lankan context at least. Right. So we will publish it and then there will be the users and benefiting a lot. Okay. So this is just an assignment but you can develop it for your higher studies as well the future research work which we are going to start next year. Right.

### 00:36:46–00:37:54

According to the time table. So you are going to do a project and then you may continue that one in large scale or maybe extended versions. Right. I see a project part as well so then you are not doing everything from the scratch what you started can be further implemented. Right. So intelligent knowledge systems. Okay. I think about it and just few ideas I would like to share in the last day of the lecture. Right. And you might bring these things into practice. Okay. Let's start about the web ontology language. Yeah. That's a good question from Ranasinghe. It is about whether they should develop a domain ontology or application ontology. So my preference is for application ontology. Okay. So model for a particular application. So that is much useful but you do need to incorporate the domain knowledge there. Right.

### 00:37:54–00:39:06

Okay. Develop application ontology. Right. So we are going to learn about all what is it? Web ontology language. Right. So all. So that is why when you go for semantic web courses. Right. And they are published book. So all books are having a nice all image and the cover. Right. Have you seen it? How? Right. So if not go and do a Google search and then you can get lot of books with that like in single we have B the the picture will be there on the cover. Right. So that is all. And that's the meaning of you know that animal is called all but we represent here semantic web ontology using all as the actual synonyms or abbreviation. Okay. Web ontology language O W L. They have subbed it. Make it nice that everyone can remember. So that is why it is called all not wall.

### 00:39:06–00:40:09

So all is a web ontology language but if you go to the ontology you just created though I have shared with you all. Right. So last week last two weeks. So and that ontology is in this all language. Right. So you don't have to write it. You just use the prodigy and then like tool you will be able to generate your all ontology ontology is in the language and we will be having this sort of important assumption we call it open world assumption pretty important. Right. But this is different from what we observe and we used to right. We used to see that absence of some information means there are no such information. So there is a negation of the information. Right.

### 00:40:09–00:41:09

For an example. Okay. If I don't say that if I don't say about an assignment right if I did not announce anything about assignment what will you get? Assignment. I didn't say anything about assignment. I didn't assume that. In what we do infer because I did not say right you assume that there are no assignments for the module. Isn't it right. If I did not say there are no assignment for an example if the timetable did not circulate you assume that no lectures. Right. See the action and the information you receive. So that means you are in the state of absence of information. Right.

### 00:41:09–00:42:13

Absence of information and you're deciding as no. Negative. Right. Now timetable shared therefore you assume no lectures. Okay. Right. I did not mention anything about it therefore I assume there is no such requirement. Right. So that is the first thing you need to follow in this ontology construction process. So you need to make sure that if you do not say something if the fact is silent right it should not be evaluated as negative information. That means you should not interpret it as it's not there. Right. Okay. So first for an example and when you are filling out a form right. So purposely you did not add an age. Right.

### 00:42:13–00:43:08

That's common sense. Okay. You didn't mention the age. How old you are. If you do not mention the name sometimes we used to say it as no name. No age. But it is wrong. Right. It's wrong. It has an age but it hasn't provided that information. So therefore you need to know that even they have not been mentioned there can be or there cannot be worst case they are right. The worst case you are right. Okay. So then but remember that when it comes to the ontology like we are developing a knowledge for machines percuss independent intelligent tool then we need to ensure that if we don't say anything right. So it should not be interpreted as no. Okay. Right.

### 00:43:08–00:44:19

The second assumption is that there is no unique name assumption. You assume this one highly in your programming. Alright. In programming you write x and y are two variables. And you assume x is different from y we know letters are different and these are two different things and you assume that they are four x cannot be equivalent to y x is unique y is unique. Did you say anywhere about it? No. But how did you assume that they are unique because you give different unique labels. Right. And for an example you assume that right. Let's say Benjamin. Okay. Benjamin and Ambul Dania are two individuals in my two students in my class. Why? Names are different. Right.

### 00:44:19–00:45:29

Unique name assumption they are not the same. Therefore they are different. But maybe right. Ambul Dania has a part name has another name called Benjamin maybe. Then they are not different. Right. They are not different. They are the same. Okay. So in ontology again we need to assume that no unique name assumption. Right. So that is there is another thing like one might remember one day one of you ask that question. Right. So why we are making siblings disjoint. Remember making siblings disjoint. Okay. So we define multiple classes and we made them disjoint. Purposely. You might say that no need to make them disjoint because they are different name. One day we call it Magaretha Pisa. The one is called Americana Hot. Magaretha is writing in different spelling. Magaretha is writing in another set of spelling. So they are four spelling differences.

### 00:45:29–00:46:32

Make them unique and those are unique. So why do you have to make them disjoint? But in ontology. Right. So we have another assumption. Names are not unique. Right. You have to specifically tell them these are different. So that is why we made them disjoint. They are different. Common terms. Got it. Right. So remember that these open word assumption and no unique name assumptions together. Right. Together brings your ontology designing roles. So here we follow them very strictly and don't forget to mention that. And we do have all light, all DL and all one full. Okay. So different level of semantics. And first order logic we widely use. Right.

### 00:46:32–00:47:36

So that's a semantic fragment of first order logic. And these all one we have different cases. The conceptual hierarchy will be there in all light. And all description logic has more powerful than the all line and conceptual hierarchies. And then the all DL and RDFS both will be incorporated in all full and then first order logic can be defined using first order logic. Expressions will be handled by all one. Right. So that is all one version. Right. So then we do have all one description logic and all one full. Right. So we will be able to see different level of abilities of these tools of these versions to capture the semantics. So that's what it says. So basic logical expressions can be done by all light. Right.

### 00:47:36–00:48:35

Basic. Very basic. Okay. So if this is there, if this is true and there is there, then the other one is true. And if there are nails and the voice, like if and only, kind of very simple facts and rules can be modeled in all light. But our full all one is far better than these basic ones. So they have very high power. Okay. Here the different versions and what axioms and class constructs are there. And so no need to dig in deeper there. So what we are doing is. Right. All two. Okay. All two. All two has more powerful bibontology language. Right.

### 00:48:35–00:49:40

All. So we have different logic component here. Right. So multiple flavors. And together they will be able to represent the class hierarchy and descriptive logic. And here we do have different logic roles. And we have the semantic web logical expressions and riffs. And plus we will be able to get the first order logic. And now two is far better, more powerful than one. All right. Okay. So our two will be more representative. Because it's more powerful and we will focus on that too. And it provides this turtle serialization. You learned about RDF XML, LAL XML and I ask you to say and forget about Manchester syntaxes. Right.

### 00:49:40–00:50:39

So those four different editors and different versions you also saw that in the prodigy you can download it in any type, any representations. Right. And we have to rely on this turtle. The concise and easy readable format. Right. The turtle terse. So this is the representation we are going to use to model our knowledge. Okay. Right. And yeah. You learned these parts. You know what classes, what individual, what properties. Right. So those are concepts. And we will be able to get the first one. Right. So those are concepts and we learn about these. Right. So just have a look at it and quick look at it. What we did create, all thing and all nothing. So you got to know about these representation in our class. Right.

### 00:50:39–00:51:35

So we looked at these individuals and the properties. Right. How to write a property and let me share examples. So might be easier for you. Okay. So this is what we have created. Right. So when comes to the classes. Right.

### 00:51:35–00:52:35

So this is how we create a class. So you give the class name and say it's our class. Right. And these are restrictions we define it if you remember. Right. So what it should be a name, what type of topic it should have. Right. So based on different some value property restrictions. Right. So if you forget about this part and basically if you want to define a particular class, particular class label is a class. Right. So for an example, American hot tea is an old class. So how to do that we have to type RDF type R class. Okay. So likewise. So we have a pro associate a definition for every class definition. So you had to write America and a piece or DFT type all class. Right.

### 00:52:35–00:53:47

So this all comes with the definition of the web ontology language. And it says so this concept here represented as a class. So then subclass of America and a piece can be created instances of this one can be created. Right. So similar to object oriented concepts. And when you create such instances of this America and a piece, I remember we have developed Margarita piece of instance. Right. Okay. And so these are the individuals or instances. So we have created for an example. See, we have example Margarita. What is it? And it is an individual of this. It's a name individual. It's a type of named individual.

### 00:53:47–00:54:45

Right. And it has calorific content value to 63. Right. So property has calorific content value is a property. The value is this. Right. And it is it's a name the individual format. Right. And we have American hot piece instance. So called quaterniformageo. And then it has the calorie value of 723. You can see two additions were added. Right. It's a name individual. So that is another way to represent individuals. Right. So in your class or definition. And also here it's a type of American hot piece. Okay. So this language is all web ontology language. Right. And it is represented in this RDF turtle test normalization. Right.

### 00:54:45–00:55:56

So likewise we developed the veggie masala instance. Okay. It's a type of extreme veggie masala. So that's the class we did wine. And then it's a type of veggie masala. So, it's an individual, a unnamed individual, right? It has the calorie value 40. So, that's how it goes. So, you could remember that and these restrictions and the hour anyway, it's nothing new to you. It's already being used in your case, right? And now this is where we have used this individual definition in our. So, you have to use either this format or this format. What does it say? You can define it as a membership to a class. You can say Mathi is a person or you can say Mathi is our named individual, right?

### 00:55:56–00:58:02

So, both the representation represent Mathi is a person. And if you want to say Italy is a country, how do you do that? Italy is a country. What do you need to define first? Type N's and G's.

### 00:58:02–00:59:12

Okay, right. Italy is a country, is that enough? I told you to, yeah, yeah, it's a country. Then country is what? What is country? Good. Italy is a country. Countries are our class, wonderful. All right, Italy is a country, countries are our class, great. So that's how, yeah, you have to add like this first you have to tell, you have to write two statements, the first one. Person is our class, like that you have to say country is our class and Italy is either all named individual or Italy is a country, okay? Both ways, good. Okay, right. Now we will look at this object properties and data type properties, how those two could be written and we observe that too. We say the has-fed is an object property, so you know what is meant by, object property now, right?

### 00:59:12–01:00:25

It maps from individuals in one class to another. So has-fed is an all object property, so they not, and then they do have to have dominant ranges, you remember you went and mark these parts, right? So let me show you how did you do in a strategy, all, right? So they started from this one as a data properties and these object properties, right? So remember that we had defined two properties, has-based and has-ingredient. Has-based is an object property, here domain is pizza and range is pizza base. And every object property have to have for like, you know, domain and range values. And then we do have has-ingredient which is again object object property and additional constraints. So you could read, this is easy to read and you might be wondering why these are coming,

### 01:00:25–01:01:37

but you now know, okay? So our case we designed it and we generated this one, so you don't have to write this, but you need to extract the knowledge and when you are writing sparkle query, you need to know what information does it have, right? You need to have this knowledge base to write sparkle query, okay? So you should be able to read it, then you understand as the designer, right? So if your solution, okay, as a architect or whoever, now when it comes to these intelligent solutions, you should be able to go through and understand what are their classes, soft classes, right? And how to define object property, what is this? So now remember that has-piciness is not a sort of, not only object property, but it's a transitive property too, okay?

### 01:01:37–01:02:48

So this is how we define object property. Has-ingredient is all object property. So very straightforward natural English and then you can find these definitions which are easy to understand, right? So it's in normal language, so what we talk is, has been written as it is, so that's it, right? So not like any programming language and you don't need to remember why this one is there. Okay, so we have has-pit which is an object property, author is an object property, has-domain is person, range is pit, right? The ranges, so what is that mean? Author is an object property, domain is person, range is pit, correct?

### 01:02:48–01:04:15

Can it be true? Author should map person to a pit or book, book, right? B1, B1, right? So we do have object property, name, person to book, right? Not pit, it should be book, okay? Correct your slides when you receive it, right? Has-pit then. If you are defining this, every author has a pit, but only to be author like there you could be a person has a pit, right? So in this example, right, it's quite mis-confusion, there is a confusion, so you may remove it.

### 01:04:15–01:05:49

Okay, understood? And then data properties are like birth year, it's a data type property and again you had to map it into a constant value, or literal we call it, right? Now look at this example, now identify who the individuals are. Can you send their names? I have 44 students, of basically 43 students, the last one will be me.

### 01:05:49–01:08:06

So we have two classes, person and pet. Every person has a pet, has pet property, they can connect, right? Who are the instances? George Orwell and Cat is a pet. It is a class, yeah, Cat is an individual here. So if you have a cat named Rosie, you can type Rosie is a pet. You can write another subclass of pit class called Cat class. Okay, either way you model your knowledge in that way. Right, what are the object properties? Right, so the birth year has picked these object properties and they have integer values

### 01:08:06–01:09:40

here.

### 01:09:40–01:10:55

Right, very good. You know how to identify properties and individuals and different types, right? So here we have already done these parts when designing an ontology, but what it directly says. And here we are defining instances of book, right? 1984 and defining their genres. One is political fiction, the other one is science fiction, the other one is dystopian fiction. So three fictions and we define kind of books, right? So if you want to define any concepts in your ontology, that is how it could be. And then we have the hour class hierarchy, super class or class relation, right? And you remember that we have to mention that they are disjoint from each other, book is disjoint with writer.

### 01:10:55–01:12:09

This is another way to represent the disjoint classes. So we have to say that all classes are disjoint, right? If you remember, I went to the prodigy and they are undeaded, I made all classes disjoint and by doing that you added this one. And this is a kind of like nod, blank nod. The class has no label and it's a disjoint class and you can describe members. And equivalent classes as well as similar classes can also be described that way. You can add, they are different from close, okay? And to say that they are two different things. So 1984 is a novel and the same novel represented by this label. If you want to say that those are two different novels, so you have to add all different from. Okay? And that is how you say these open world assumptions, okay?

### 01:12:09–01:13:40

And you have no unique names. Okay, right, yeah, that's basically about the owl.

### 01:13:40–01:15:15

Right, with that one like we have covered almost all the concepts and let me discuss the question paper with you. And with that one we can conclude the session after discussion of the paper. Okay, right, and we will see.

### 01:15:15–01:16:27

Right, so this is an old exam paper, so not for your batch and it's for earlier badges, right, so yeah. From my badge 18, right? So the covered concepts are the same, right? And basically I'm planning to have two sections. Structure will be different, right? So we'll see, okay? But you have some sort of MCKs and short answers questions and essay type questions. And you had to answer short answers questions on the model and essay type questions, so I will see, I basically have a round, big number of of students, right? So we'll see, okay, the marking efficiency and everything, so need to plan. We have anyway basically two hours question paper, right? So it's an open book, right?

### 01:16:27–01:17:39

So you can't, you know, copy from the GPT tool, generative. Tools are not supposed to be used at the examination because remember that I also have the same accessibility, better than yours, so we have paid versions. And in that situation, so our tokens will be, right, you know, better, right? So you're using free version, so you're having access to the limited editions. And they are not so good, right? And but yeah, we will be able to see what you have done with GPT and therefore there will be a punishment. And please be careful and don't worry when your mark is reducing, so why the mark's reduced. So if you have copied from GPT and we can also say it, check it, and then you will definitely be getting a logo grade, right? Sometimes that might be a reason for you to fail the subject.

### 01:17:39–01:19:00

Therefore, you are not accessible, you are not allowed to access any of those tools, but you can refer not, okay? So there is open book examination. And there are no exceptions, so all new questions are to be answered. The very first section I basically used to give kind of like, you know, the MCQ questions. So this part we just discussed about these open world assumptions today. And based on that, we are asking here the first question. So what is it, what's the role of open world assumption in ontology development? And the question is about this, all the terms you are familiar with and then you need to check whether which of the following belongs to knowledge represent layer and semantic web technology stack, right? So the, yeah, the questions are coming from these examples of your eyes.

### 01:19:00–01:20:11

So we talked about your eyes and how to represent this particular piece of knowledge, which exact technology or which exact clause is needed, a concept is needed. So the question is, what is the best knowledge representation technique for this? Should it be a kind of RDF triple or should it be a container, should it be a collection or should it be RDF verification? Which one is the best suitable concept to represent this knowledge? And also I gave kind of like the question form so you could see it's not directly like copy

### 01:20:11–01:21:24

pasting from your lecture notes or GPT, right? So you are killing your time, time is very strict and this time we will manage only to two hours, right? Very critical and don't waste your time searching in the web. And learn and come, okay, so what is the best way? There are only seven human organs. No new human organs would be discovered in the future. So what is the best concept to represent this piece of knowledge? So again it's a collection, okay, because no new human or new human organ would be discovered in the future. So there are no addition to the existing concept, okay. So it should be a collection if there are no additions, right?

### 01:21:24–01:22:35

There are three houses in a school, the managers will add another house in the future. So in that situation, they will have management, add another house in the future so that there can be additional concepts in the future, okay. So you cannot have it as a collection, it should be a container, right? And the sparkle in points, triples are there and what is the output of this query? So asking questions from sparkle and the given rules, the knowledge is there. You should be able to see what is the output of this, so we mentioned that property parts, okay. The plus is not a mistake there, okay. So many questions, so many people or the students have asked, is there any typo here in this question while the plus symbol comes? Okay, so there are no typos, the plus is part of the sparkle query.

### 01:22:35–01:23:50

You know that, right? So then what the output rates. So this takes time, right? So don't just put and get the answer. So you are, remember that you are going to become AI expert, not the AI user, right? So therefore we don't check whether you use the AI tool to get these answers, that's not our main purpose. And Sumana, Kamala, Anurag, okay, and cannot be accomplished, which of the following cannot be accomplished at public sparkle in points, right? So we know that federated queries cannot be executed at the public sparkle in point, right? And you cannot delete a triple from public sparkle in point, okay. So those two actions are prohibited, but we can transform to the transformation retrieval right from those.

### 01:23:50–01:25:04

Okay, right. Yeah, you're asking me the paper, but I have observed the last few years, okay, as a supervisor for many courses and the examination, I found that students are keeping these past papers and they come up with answers and during the examination, they try to map this given question to this question, but they are doing is searching, right? And if they find the name or part of the question and they will copy the answers and do things, okay, so that's the carpenter's job. I don't think you do need a degree, master degree for that. Okay, if it is the purpose, you are killing your time, right? The past papers, now I'm sharing, so you keep a kind of screenshot or copy, I know, you can see the questions, right? So you are recording, some of you are recording. So now I'm opening it here, okay, so you have to spend few minutes at least to read it and

### 01:25:04–01:26:25

write, okay, so therefore this will not be given as it is, right? So if you want, you may make note of it, right? So otherwise, so you are just trying to do the shortcuts and not learning the subject. I don't want to see that part, right? So my question needs for your understanding, right? So I need your understanding to give a good grade, so if you want to get A+, and if I need to endorse you with A+, you need to demonstrate good understanding about these concepts. So when you answer questions, I know you understand the subject. So the ones who have answered, like always there are six, seven students, so they always send the answers, okay, I noticed that, and there are some students who have never replied or never answered a question, so then it's very rare that they will be getting A+. Okay, so I'm not giving you a easy way, and the question papers cannot be shared like

### 01:26:25–01:27:39

we will be putting into a group something, and we will add the model later on, right? So after the exam, but yeah, I don't know what purpose you're asking this for. I'm not taking the same question, okay, my questions are not repeating in subsequent examination, so they are totally new, right? So I don't have that practice, I'm not borrowing existing questions and putting that in there, right? So I make new questions every time. So just to find the standard of the questions, so I think you would refer this is enough, right? So you study everything, okay? So not the A-level examinations where the people says, if you practice more questions, you will be able to see the similar question in the exam, you can pass, but we are far above that, okay? aSo we are knowledge creators, okay?

### 01:27:39–01:28:49

So knowledge creators cannot be formed by only copying the same, okay? The knowledge is not novel, but you need to think and let your, the brain works. Hippocampus, so you know the part of the brain called hippocampus. So they were used to tell you that if your hippocampus is high, then you are going to go to campus, right? So similar to that, then hippocampus is big, high, powerful, okay? It powers when you study and remember, okay? So if it is high, then definitely you can get A+. Let your, you know, real powers work, not these cheap tricks, right? If I discuss more about these ideas, so we now learn about the functional properties and also the semantics at specificity level.

### 01:28:49–01:30:00

So control vocabulary, taxonomy, apontology, right? And the following properties are there and, you know, functional properties, which are these functional. But why this is not functional siblings of? No, it's the name. Why this is not functional? Birth mother is a functional property, date of birth is a functional property, because you can only have one value. Siblings, any two people can be siblings. No need to be having A sibling of B and A sibling of C, right? The sibling of can be connected to multiple values. So we call it non-functional, okay? Which of the following properties are symmetric property? As symmetric in the sense we have birth mother, teacher of, sibling of, right? So those are there. As symmetric, not symmetric. You cannot say A is birth mother of B, you cannot say B is birth mother of A, okay?

### 01:30:00–01:31:13

As symmetric, not symmetric. And we do have a figure here. You know, these are like Santa Barbara region and it's in California, and it is a part of US, right? So then A is located in B, B is located in C, and this is a transitive property, right? And transitive inferences were given. It is Santa Barbara located in US region, okay? It's transitive property. And we do have other properties here located. Dean is a subtype of object property and subtype of transitive property, okay? So we have those information. And you read this for two questions, 16 and 17, right? Then 16, the question is what is the following, what is the true statement regarding this diagram, right?

### 01:31:13–01:32:24

California is located in US region, it's true. And California is an object property wrong, it's a data type property wrong. US region is located in Santa Barbara, no. It should be the other way if I have a question. This question is very straightforward and too easy, right? But if I type this one, yeah, that's another answer here. If I say Santa Barbara is located in US, right? That is more realistic. That is more difficult and good, right? The other one is very straightforward. Okay, you may expect that sort of answering. So what are the inferences? So this is a part of inferencing case, right? So the same thing.

### 01:32:24–01:34:13

And yeah, expect that sort of questions, okay? So what is the relationship? Is a represent the border category? That's the difference between East and part of. And optional clauses we learn under SPARKL, right? What does it really mean? What's the purpose of that optional keyword?

### 01:34:13–01:35:14

Optional is stating you that look wrong and try to get that information if exist. Yes. So only if exist. Exceptional, if it is not there, they won't worry about it, but they will definitely give you, they will definitely give you a mapping only when the mapping is there. Yeah, binding keywords, it's bound, right? So those discussed in detail. And the section B, and this one is pretty small, but this time I'm trying to give you more short answer questions and say, kids, which are a bit harder than this, okay? Right.

### 01:35:14–01:36:26

So now you have RDF schema, right? So you should be able to write a query to retrieve the details. The first one I'm asking, looking at this RDF reports store, right? So display all people known by Bob and other than 20, right? Who are the people known by Bob and who are the people older than 20? A boat should be satisfied. And for that you have to have a wear close select star from Bob and wear the stripper matches. And filter cases where it is greater than 20. And again it's a display people who know people who are born in who know people born in a video, right? So first it's an nested query, or maybe first you have to retrieve the people of YA who are

### 01:36:26–01:38:26

in a video and then retrieve the details of it. So you can write it as a nested query. We also learned about nested query. And this is just one way to write things, not the way, okay? But this is a way to write this audio. And also here you remember that we wanted to check certain things. We check whether there is any person with their, in any part of their name, right? So that is a regular expression. We are checking a pattern, right? Part of this string in their name. So the name and day when they need a regular expression, filter this regular expression so they will be able to retrieve the people. But not details of those people. We just get yes or no answer, quite only the asked words.

### 01:38:26–01:39:38

And again, so it's kind of like an aggregate function. So quite easy, right? Isn't it? The paper is critical. Not critical, very easy. How do you feel after reading these questions? Yeah, how do you feel it? And the second part, again, the second question about the ontology, right? So I'm asking you to develop a small ontology, design an ontology. And then make sure that you could retrieve, right, details about these ontologies. So according to the ontology, you have defined, right? So this ontology should be developed for the Ministry of Health, ASEOM. And you ask to develop an ontology for AI health system, right? So they are developing this AI health system using ontology because there are certain rules

### 01:39:38–01:41:05

and concepts about these patients and diseases, symptoms and everything needs to be recorded. And more semantic inferences are to be done in the AI systems, not only like looking at the x-rays and give suggestions, right? So not only these few machine learning based solution, right? But it's a kind of knowledge based systems. That purpose is to identify diseases given the symptoms. Okay, you have to tell what symptoms contributing to what disease and what medication, what side effects, okay, what are the cases. And design an ontology that can be used in this AI based system. Okay, so read the question carefully, you need to design it, right? What the classes are, instances, relationships and restrictions. Okay, so those will be expected here. Then based on your ontology design, you need to give a primitive class examples, right?

### 01:41:05–01:42:18

And what are the functional properties, transitive properties, symmetric properties? So what is patient age in this context? What type of properties? No, patient age. Nagudvitana, what is the answer? Subash, it's a functional property, Madam. Yeah, good. It's a functional property, very good. Because it only has one value. And any transitive property or symmetric property?

### 01:42:18–01:43:39

Any transitive property?

### 01:43:39–01:44:53

Who could answer me? No, different drug types are there, right? So one interact with other, let's say aspirin, okay? We have one drug type called aspirin. It interacts with warfarin, right? So let's say warfarin. So then warfarin interacts with aspirin, aspirin interacts with warfarin. So this double, the dead cells sort of like symmetric. Can you give me another example for this transitive property?

### 01:44:53–01:46:09

So if you have, you could see that one unit, I see you located in hospital and then let's say Colombo Hospital and it is located in Colombo. So then it's a transitive property where I see you located in Colombo, right? Any examples, so this is kind of like medicine or drugs based scenario. So this is transitive property based on the locations. Yeah, symptoms of, what is it you're suggesting? Symmetric property, drug interacts with drug, okay?

### 01:46:09–01:47:23

Drugs having symptoms of, okay. Lungs low part of lung, lungs part of respiratory systems, yes. So that's a transitive property. Yeah, very good. Thank you, Subhashini. Right, yeah, those things you may think and write. So not from the book. Then you need to understand what is a transitive property, okay? The common question can be expected for your examination, right? So I might ask different types of properties, functional properties, transitive, symmetric, asymmetric, right, based on a given domain, different domain. I may not talk about this hospital domain again, right, health systems. So it has been already discussed in a paper. If you have access and then it is gone, right? So I may not ask the similar case. I might ask different one, okay? So that's basically depending on a different domain, but the questions will be same.

### 01:47:23–01:48:38

So you need to know what are the definitions of primitive, what are the definitions of defined classes, right, and how to identify functional, transitive, symmetric, non-symmetric, are all the features of the properties, sort of object properties, data type properties, instances, right? So you should be able to know them and apply into this domain, okay? So that is my question form, okay? So I do normally use that one. I'm asking you to define the class, heart patients. So if you're familiar with OWL, okay, you may write the definition, okay? So then OWL definition, I want to define the heart patient class, so it must have a restriction, right, diagnosed with at least one disease type. So if you remember these parts, so we wrote about the restrictions, right? So we define this American heart piece should have restrictions on has stopping and needs

### 01:48:38–01:49:53

to get value from cheese cream cheese topping, right? So that's a restriction, OWL type restriction. So this restriction definition needs to be applied here, so instead of that American heart you are defining heart patients, right? It's a type of class and it's all restriction and within bracket you write what the restriction is. So I said at least one type of heart disease, so then you need to connect with the object property, diagnosed and at least one, minimum cardinality. So you have to go for min, okay, minimum number of cardinality and connect it with the disease type, heart disease. So diagnosed with the person, patient type, okay? This is an object property restriction, I'm expecting you to write it in OWL. And also describe the purpose of the value partition in an ontology, right?

### 01:49:53–01:51:07

So here you don't need to draw the diagram, you give me tree structure. So one question is asking, do we need to develop this ontology, not the circles and round and then you define it, okay? Patient emergency, OPAD, right? OPAD patient, patient come for clinic, right? So this way you may, not just one subclass of word is too strong. So under patient you either keep a tab, so there is also working, right? So under, like this way you may type. So you don't need much time to spend on drawing circles and lines, so you may write

### 01:51:07–01:52:25

the classes are this, properties are this and then objects are this, right? So you write everything, okay, in your box provided. Don't copy paste from GPT, I'm not sure whether it could give all the answer formats I expect. Okay, right, anybody else who needs more explanation about this ontology designing here this question? Yeah, if so, send me. Right, what is the purpose of value partition in ontology, identify a value partition that can be included in the design ontology and adults, young and kids, so we do have these value partitions and object property examples, right? So value partitions, participate, first describe the purpose and give one example.

### 01:52:25–01:53:37

So these patients, based on age, you can classify with the patients, like you have here infants and then kids and then you have adult infants 0 to 5 and then kids and then doctors even you can classify, periodicians and then you can have gynecologists, you can have general physicians and you can have dentists, so on, right? That is also value partition can be created. But based on this age, this is a nice interesting example, adult, young adult, kids and you have care infants. What are the object properties according to next question? What is object property? Date of diagnosis, is it object property or data type property? It is a data type property, yeah. Now, what is object property?

### 01:53:37–01:54:48

Diagnose with, let us take some police, particular this is. Okay, right, so that is the second form of questions. So, you could see that you need to know what skills do you need to know when come to the ontology, you need to design an ontology, right? You need to identify main parts of an ontology features, characteristics and what are primitive classes, what are these property types and how to define those in now, right? And the special types of thing we discussed about the value partitions and some object properties, data type properties, right? So, everything we discussed you need to remember. So, remember that I have not discussed about this sort of domain, but I gave you a different

### 01:54:48–01:56:01

domain and I discussed what the meaning of each and every concept, okay? The other question, this one last one, the semantic web ontologies and ontologies have changed, sorry, technologies and ontologies have changed how traditional web applications are developed. Is it true? Have they changed the traditional way of ontologies so the system can be developed? Do you agree with this statement? It's so yes, justify your answers. And they are not like, you know, web of links, right? So, web technologies provide you to have web of links, right? Not the web of data and connecting to data points facilitated with TALIF, right? And heterogeneous data integration will be easy, right?

### 01:56:01–01:57:19

So, we saw that different things can easily be connected via a property addition like our same mass or COs, right? So, not with the rest. And these will be like, you know, needs to be represented pretty clearly. This is just an answer. You cannot write only this and then get full five marks, huh? This is for me the basic points, right? So, you need to elaborate a bit more. Why did you say so? And not one line thing, I want to justify what you are saying. Yeah, a few ideas that you could elaborate on. And here we have compared contrast resource description framework and RDF schema.

### 01:57:19–01:58:33

RDF and RDF schema. So, don't say RDF is singular, RDF is plural, it's wrong. Okay. So, which one of these would demonstrate higher level of semantics expressivity? Okay, so we know that RDF demonstrates better, okay, higher level of semantics expressivity. And we do have sort of unique ID's triples, okay? For all of the federated query, we have learned about federated query. Describe the role of federated query. And then you have to design a new federated query to interconnect two data sources of JANR papers and scopals as well as IEEE. And there you have three service engines you need to use in this query writing. Okay, federated query, right? Write the query. You have to write the query. Remember that you have to have three sources to be extracted data from.

### 01:58:33–01:59:45

And then we do have the papers appear both sources. Okay, so you can easily write. And then this part is from today's component. Due to the reasoning abilities, ontologies can be used to model a knowledge base for many machine learning applications. And hence support the explainability of AI. You need to give an example to demonstrate how ontologies could improve explainability. Right, so today I explained that what it could generate. It stores the details about the connections. I got an example of the houses, right? House prices.

### 01:59:45–02:01:00

And then you may get the machine learning exercise sample. And then talk about how it could be for the improved using this ontology. Right, the similar explanation was given in the morning, right? Alright, so do you have any questions regarding this paper or content cover? Probably. Right, so don't worry, you can see how many questions are there. But you need to attempt all, okay? Therefore, spend your time very wisely.

### 02:01:00–02:02:11

Do not finish it fast. I haven't seen. The one who leaves early have scored A pluses all the time. Therefore, take your two hours time and finish it. Okay, right, if you have no questions, so we can finish the class early today. Because we have covered all.

### 02:02:11–02:03:29

We'll discuss the paper. Right, so, yeah, few minutes early. Okay, mark your attendance and yeah, I wish you all the very best for your examination. Okay, and remember that the assignment is due. So what's the best day? Maybe 29th, Saturday, midnight? Or do you need the weekend as well, so you can submit on Sunday night? Where is the good deadline? If you ask, you might receive it. Sunday, midnight, okay, wonderful. Right, okay, then I'll mark it at Sunday, midnight, so that means 30th. Okay, 30th August. Right, and the best representative, whoever, please coordinate with me and then make sure that I have uploaded the link for you to submit.

### 02:03:29–02:04:42

And you know the scope of the assignment as well, right? So, no need to clarify any other thing. Right, so I can see your likely participation is somewhat limited to 37, 8. Right, so, but it says 46 years people have connected. Right, anyway, okay, good. Okay, I hope you have enjoyed and you have learned basically. You know, some concepts are pretty, like, you know, not having lots of activities, but you need to know this is working this way and that's it.

### 02:04:42–02:04:54

Right, right. Okay, thank you. Good luck for your examination. Thank you.

