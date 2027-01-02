# DuFlex: Designing Agents for Full\-Duplex Omni-Modal Models

Imagine that one day, you’re practicing a piece of music with an AI\.

**“A little slower\.”** You keep playing as you speak\. Your AI practice partner slows the accompaniment right away and circles the two bars on the score where you rushed ahead of the beat\. It counts softly while listening to you play\. Only after you’ve played those bars twice in a row at a steady tempo does it gradually bring the tempo back up\. The next day, you warm up together with those same two bars\.

To build an AI practice partner like this, we’d clearly need a full\-duplex omni-modal model that can understand which fingers you’re using to play each note, hear the rhythm of your playing, and listen as it speaks\. But would that be enough?

# DuFlex: Designed for Full\-Duplex Agents

Clearly, we’d need more\.

How does a sequence of tokens from the model become a circle on a score or a change in the tempo of the accompaniment? How do you bring months of practice history into the model’s input? How do you account for each learner’s habits and preferences?

The answers can vary dramatically from one application to the next\. We want developers to be free to decide what works best for theirs\.

**All of this requires the underlying model itself to be sufficiently customizable\.** The model needs to understand the role and goals developers give it, learn how to act in different situations, and follow the behavioral and interaction rules defined by developers even as the sights and sounds around it keep changing\.

**We want developers to have as much freedom to shape how an agent perceives the world and interacts with people as they do to shape how it thinks and acts\.**

[![DuFlex options for what an agent sees, when it listens and speaks, and how it acts and presents results](../assets/minicpmo5dot5/duflex_en.svg)](../assets/minicpmo5dot5/duflex_en.pdf)

That’s why we’re introducing **DuFlex**, a flexible paradigm for customizing interactions with full\-duplex models\. We’ve taken the first steps toward putting this paradigm into practice in MiniCPM\-o 5\.5\. DuFlex gives developers fine\-grained control over both how a full\-duplex agent behaves and how people interact with it\.

- **What should the agent see?** How wide should its field of view be? It could use a camera to observe the world around you or follow along as you browse your screen\. Within a given scene, where should it focus? Which changes should it track continuously, and which details need its attention only when you ask about them?

- **How should it listen and speak?** Along with the music your microphone picks up as you play, should the agent hear the accompaniment in your headphones? When several sounds overlap, which should it listen for and which can it tune out? When should it speak up, when should it listen quietly, and when should it act without saying a word?

- **What should the agent do, and what form should its presentation take?** What knowledge and experience should inform its decisions? Which strategies and resources should it use to get the job done? When should it demonstrate something as it explains, simply highlight a spot on the screen, or perform the action for you?

# Exploring DuFlex Together

With DuFlex, developers can start by customizing three aspects of a full\-duplex agent\.

### Context Organization

Developers can choose which audio and video sources to use and include a user’s history, personal preferences, device data, and in\-app events in the agent’s context\. They can decide what information to provide continuously and what to share only at specific moments\.

For example, an AI fitness coach could use a camera to check your form during strength training\. When you go for a run outdoors, the same coach could track your heart rate, pace, and route in real time\.

### Role and Rule Definition

Developers can use a system prompt to define an agent’s role, goals, and rules of behavior\. In full\-duplex interactions, they can also specify when the agent should step in, when it should wait patiently, and how it should respond when users interrupt or change their minds\.

For example, when you’re practicing English pronunciation, you might want your AI tutor to correct a mistake as soon as it hears one\. When you’re working on fluency, you might ask the same tutor to keep interruptions to a minimum and save its feedback for the end of the conversation\.

### Extending Tools and Actions

Developers can equip an agent with different tools and define what each tool does, what parameters it takes, and how it works\. They can also decide how the agent should adapt if the user changes their mind mid\-task and how it should report the results\.

For example, a “Find Information” tool might run a quick web search to answer an everyday question\. For professional research, the same tool could coordinate several agents to search the literature in parallel, cross\-check their findings, and compile a research report\.

To make it easier to explore these possibilities, we’ll provide the [**DuFlex Gallery development framework**](https://github.com/OpenBMB/MiniCPM-o-Demo) and a companion [**Skill**](https://github.com/OpenBMB/MiniCPM-o-Demo/blob/main/hub/.agents/skills/create-scene/SKILL.md)\. Even if you’ve never written code, you can open the project in a Coding Agent and describe in everyday language what you want your agent to do and how you want it to interact with you\.

# Looking Ahead

There’s still plenty to explore with DuFlex\. We look forward to tools that can provide agents with omni-modal feedback on the outcomes of their actions, and to agents that build on what they learn over time as they work with us\. We also envision a future where specialized skills that depend on real\-time interaction can be packaged, reused, and shared much like today’s Skills\.

**We believe DuFlex can unlock new possibilities for human–AI collaboration, empowering everyone to define the intelligent interactions they need\.**