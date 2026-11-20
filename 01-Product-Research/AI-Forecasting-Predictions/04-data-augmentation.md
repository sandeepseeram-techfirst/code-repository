## Data Augmentation

**Data Augmentation** creates extra training examples by changing existing ones in ways that keep their label, such as shifting an image or paraphrasing a sentence. It helps most when data is scarce or too uniform. Augment only the training set, only with changes that preserve meaning, and match the variation the model will meet in use.

A model trained on neat, centred examples struggles when real inputs arrive shifted, tilted or noisy. Data augmentation fixes that by adding altered copies of the training data.

Collecting and labelling data is expensive, and training data is often cleaner and more uniform than what the model will see in use. Augmentation adds the missing variation cheaply, which reduces overfitting and makes the model more robust to shifts, angles, lighting or noise.

