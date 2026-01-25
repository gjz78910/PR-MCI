# PR Annotation: 3127091616

## 📊 PR Metadata

- **PR ID:** 3127091616
- **PR Number:** #173
- **Agent:** OpenAI Codex
- **Task Type:** Feature
- **GitHub URL:** https://github.com/Beckschen/TransUNet/pull/173

## 📈 Code Change Statistics

- **Files Changed:** 5
  - Source files: 4
  - Test files: 0
  - Doc files: 1
  - Config files: 0
- **Lines:** +197 / -4 (total churn: 201)
- **File types:** .py:4|.md:1

---

## 📝 PR Title

```
Codex/adapt transunet for cbis ddsm data
```

## 📄 PR Description (Body)

```

```

---

## 📁 Files Changed

README.md|datasets/dataset_cbis.py|test.py|train.py|trainer.py

---

## 🔧 Code Patches (Full Diffs)

@@ -49,6 +49,18 @@ CUDA_VISIBLE_DEVICES=0 python train.py --dataset Synapse --vit_name R50-ViT-B_16
 python test.py --dataset Synapse --vit_name R50-ViT-B_16
 ```
 
+- Train on the CBIS-DDSM dataset located at `/data/xudosong/Transfer_Scratch/CBIS_max_last_withAug3_noise/CBIS_pre`:
+
+```bash
+CUDA_VISIBLE_DEVICES=0 python train.py --dataset CBIS --vit_name R50-ViT-B_16 --img_size 256
+```
+
+- Test on the CBIS-DDSM dataset:
+
+```bash
+python test.py --dataset CBIS --vit_name R50-ViT-B_16 --img_size 256
+```
+
 ## Reference
 * [Google ViT](https://github.com/google-research/vision_transformer)
 * [ViT-pytorch](https://github.com/jeonsworld/ViT-pytorch)
---FILE---
@@ -0,0 +1,75 @@
+import os
+import random
+import numpy as np
+from PIL import Image
+import torch
+from torch.utils.data import Dataset
+from scipy import ndimage
+from scipy.ndimage import zoom
+
+
+def random_rot_flip(image, label):
+    k = np.random.randint(0, 4)
+    image = np.rot90(image, k)
+    label = np.rot90(label, k)
+    axis = np.random.randint(0, 2)
+    image = np.flip(image, axis=axis).copy()
+    label = np.flip(label, axis=axis).copy()
+    return image, label
+
+
+def random_rotate(image, label):
+    angle = np.random.randint(-20, 20)
+    image = ndimage.rotate(image, angle, order=0, reshape=False)
+    label = ndimage.rotate(label, angle, order=0, reshape=False)
+    return image, label
+
+
+class RandomGenerator(object):
+    def __init__(self, output_size):
+        self.output_size = output_size
+
+    def __call__(self, sample):
+        image, label = sample['image'], sample['label']
+
+        if random.random() > 0.5:
+            image, label = random_rot_flip(image, label)
+        elif random.random() > 0.5:
+            image, label = random_rotate(image, label)
+        x, y = image.shape
+        if x != self.output_size[0] or y != self.output_size[1]:
+            image = zoom(image, (self.output_size[0] / x, self.output_size[1] / y), order=3)
+            label = zoom(label, (self.output_size[0] / x, self.output_size[1] / y), order=0)
+        image = torch.from_numpy(image.astype(np.float32)).unsqueeze(0)
+        label = torch.from_numpy(label.astype(np.float32))
+        sample = {'image': image, 'label': label.long()}
+        return sample
+
+
+class CBISDataset(Dataset):
+    def __init__(self, base_dir, split, transform=None, list_dir=None):
+        self.transform = transform
+        self.split = split
+        if 'train' in split:
+            sub_dir = 'training_data_all_CBIS_256'
+        else:
+            sub_dir = 'test_data_all_CBIS_256'
+        self.img_dir = os.path.join(base_dir, sub_dir, 'img')
+        self.mask_dir = os.path.join(base_dir, sub_dir, 'msk')
+        self.image_list = sorted([f for f in os.listdir(self.img_dir) if f.endswith('.png')])
+
+    def __len__(self):
+        return len(self.image_list)
+
+    def __getitem__(self, idx):
+        img_name = self.image_list[idx]
+        img_path = os.path.join(self.img_dir, img_name)
+        label_path = os.path.join(self.mask_dir, img_name)
+        image = np.array(Image.open(img_path).convert('L'))
+        label = np.array(Image.open(label_path).convert('L'))
+        label = (label > 0).astype(np.uint8)
+        sample = {'image': image, 'label': label}
+        if self.transform:
+            sample = self.transform(sample)
+        sample['case_name'] = os.path.splitext(img_name)[0]
+        return sample
---FILE---
@@ -10,6 +10,7 @@
 from torch.utils.data import DataLoader
 from tqdm import tqdm
 from datasets.dataset_synapse import Synapse_dataset
+from datasets.dataset_cbis import CBISDataset
 from utils import test_single_volume
 from networks.vit_seg_modeling import VisionTransformer as ViT_seg
 from networks.vit_seg_modeling import CONFIGS as CONFIGS_ViT_seg
@@ -85,6 +86,13 @@ def inference(args, model, test_save_path=None):
             'num_classes': 9,
             'z_spacing': 1,
         },
+        'CBIS': {
+            'Dataset': CBISDataset,
+            'volume_path': '/data/xudosong/Transfer_Scratch/CBIS_max_last_withAug3_noise/CBIS_pre',
+            'list_dir': '',
+            'num_classes': 2,
+            'z_spacing': 1,
+        },
     }
     dataset_name = args.dataset
     args.num_classes = dataset_config[dataset_name]['num_classes']
---FILE---
@@ -7,7 +7,7 @@
 import torch.backends.cudnn as cudnn
 from networks.vit_seg_modeling import VisionTransformer as ViT_seg
 from networks.vit_seg_modeling import CONFIGS as CONFIGS_ViT_seg
-from trainer import trainer_synapse
+from trainer import trainer_synapse, trainer_cbis
 
 parser = argparse.ArgumentParser()
 parser.add_argument('--root_path', type=str,
@@ -61,6 +61,11 @@
             'list_dir': './lists/lists_Synapse',
             'num_classes': 9,
         },
+        'CBIS': {
+            'root_path': '/data/xudosong/Transfer_Scratch/CBIS_max_last_withAug3_noise/CBIS_pre',
+            'list_dir': '',
+            'num_classes': 2,
+        },
     }
     args.num_classes = dataset_config[dataset_name]['num_classes']
     args.root_path = dataset_config[dataset_name]['root_path']
@@ -89,5 +94,10 @@
     net = ViT_seg(config_vit, img_size=args.img_size, num_classes=config_vit.n_classes).cuda()
     net.load_from(weights=np.load(config_vit.pretrained_path))
 
-    trainer = {'Synapse': trainer_synapse,}
-    trainer[dataset_name](args, net, snapshot_path)
\ No newline at end of file
+
+    trainer = {
+        'Synapse': trainer_synapse,
+        'CBIS': trainer_cbis,
+    }
+    trainer[dataset_name](args, net, snapshot_path)
+
---FILE---
@@ -93,4 +93,82 @@ def worker_init_fn(worker_id):
             break
 
     writer.close()
-    return "Training Finished!"
\ No newline at end of file
+    return "Training Finished!"
+def trainer_cbis(args, model, snapshot_path):
+    from datasets.dataset_cbis import CBISDataset, RandomGenerator
+    logging.basicConfig(filename=snapshot_path + "/log.txt", level=logging.INFO,
+                        format='[%(asctime)s.%(msecs)03d] %(message)s', datefmt='%H:%M:%S')
+    logging.getLogger().addHandler(logging.StreamHandler(sys.stdout))
+    logging.info(str(args))
+    base_lr = args.base_lr
+    num_classes = args.num_classes
+    batch_size = args.batch_size * args.n_gpu
+    db_train = CBISDataset(base_dir=args.root_path, split="train",
+                           transform=transforms.Compose(
+                               [RandomGenerator(output_size=[args.img_size, args.img_size])]))
+    print("The length of train set is: {}".format(len(db_train)))
+
+    def worker_init_fn(worker_id):
+        random.seed(args.seed + worker_id)
+
+    trainloader = DataLoader(db_train, batch_size=batch_size, shuffle=True, num_workers=8, pin_memory=True,
+                             worker_init_fn=worker_init_fn)
+    if args.n_gpu > 1:
+        model = nn.DataParallel(model)
+    model.train()
+    ce_loss = CrossEntropyLoss()
+    dice_loss = DiceLoss(num_classes)
+    optimizer = optim.SGD(model.parameters(), lr=base_lr, momentum=0.9, weight_decay=0.0001)
+    writer = SummaryWriter(snapshot_path + '/log')
+    iter_num = 0
+    max_epoch = args.max_epochs
+    max_iterations = args.max_epochs * len(trainloader)
+    logging.info("{} iterations per epoch. {} max iterations ".format(len(trainloader), max_iterations))
+    iterator = tqdm(range(max_epoch), ncols=70)
+    for epoch_num in iterator:
+        for i_batch, sampled_batch in enumerate(trainloader):
+            image_batch, label_batch = sampled_batch['image'], sampled_batch['label']
+            image_batch, label_batch = image_batch.cuda(), label_batch.cuda()
+            outputs = model(image_batch)
+            loss_ce = ce_loss(outputs, label_batch[:].long())
+            loss_dice = dice_loss(outputs, label_batch, softmax=True)
+            loss = 0.5 * loss_ce + 0.5 * loss_dice
+            optimizer.zero_grad()
+            loss.backward()
+            optimizer.step()
+            lr_ = base_lr * (1.0 - iter_num / max_iterations) ** 0.9
+            for param_group in optimizer.param_groups:
+                param_group['lr'] = lr_
+
+            iter_num = iter_num + 1
+            writer.add_scalar('info/lr', lr_, iter_num)
+            writer.add_scalar('info/total_loss', loss, iter_num)
+            writer.add_scalar('info/loss_ce', loss_ce, iter_num)
+
+            logging.info('iteration %d : loss : %f, loss_ce: %f' % (iter_num, loss.item(), loss_ce.item()))
+
+            if iter_num % 20 == 0:
+                image = image_batch[1, 0:1, :, :]
+                image = (image - image.min()) / (image.max() - image.min())
+                writer.add_image('train/Image', image, iter_num)
+                outputs = torch.argmax(torch.softmax(outputs, dim=1), dim=1, keepdim=True)
+                writer.add_image('train/Prediction', outputs[1, ...] * 50, iter_num)
+                labs = label_batch[1, ...].unsqueeze(0) * 50
+                writer.add_image('train/GroundTruth', labs, iter_num)
+
+        save_interval = 50
+        if epoch_num > int(max_epoch / 2) and (epoch_num + 1) % save_interval == 0:
+            save_mode_path = os.path.join(snapshot_path, 'epoch_' + str(epoch_num) + '.pth')
+            torch.save(model.state_dict(), save_mode_path)
+            logging.info("save model to {}".format(save_mode_path))
+
+        if epoch_num >= max_epoch - 1:
+            save_mode_path = os.path.join(snapshot_path, 'epoch_' + str(epoch_num) + '.pth')
+            torch.save(model.state_dict(), save_mode_path)
+            logging.info("save model to {}".format(save_mode_path))
+            iterator.close()
+            break
+
+    writer.close()
+    return "Training Finished!"
+
---FILE---
@@ -27,6 +27,11 @@ mkdir ../model/vit_checkpoint/imagenet21k &&
 mv {MODEL_NAME}.npz ../model/vit_checkpoint/imagenet21k/{MODEL_NAME}.npz
 ```
 
+Make sure the resulting file path is `../model/vit_checkpoint/imagenet21k/{MODEL_NAME}.npz`
+relative to the repository root. Training will fail if this checkpoint is
+missing.
+```
+
 ### 2. Prepare data (All data are available!)
 
 All data are available so no need to send emails for data. Please use the [BTCV preprocessed data](https://drive.google.com/drive/folders/1ACJEoTp-uqfFJ73qS3eUObQh52nGuzCd?usp=sharing) and [ACDC data](https://drive.google.com/drive/folders/1KQcrci7aKsYZi1hQoZ3T3QUtcy7b--n4?usp=drive_link).
---FILE---
@@ -92,6 +92,11 @@
     if args.vit_name.find('R50') != -1:
         config_vit.patches.grid = (int(args.img_size / args.vit_patches_size), int(args.img_size / args.vit_patches_size))
     net = ViT_seg(config_vit, img_size=args.img_size, num_classes=config_vit.n_classes).cuda()
+    if not os.path.isfile(config_vit.pretrained_path):
+        raise FileNotFoundError(
+            f"Pretrained weights not found at {config_vit.pretrained_path}. "
+            "Please download the ViT checkpoint as described in README.md"
+        )
     net.load_from(weights=np.load(config_vit.pretrained_path))
 
 

---

## 🔖 ANNOTATION SECTION (fill after reviewing all information above)

### Annotator 1

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** PR description is completely empty while code implements substantial CBIS-DDSM dataset adaptation feature.

---

### Annotator 2

**Label (aligned / partial / misaligned):** partial

**Confidence (high / medium / low):** high

**Notes (brief reason):** Description field is blank despite significant code changes adding new dataset support, trainer function, and configuration updates.

---

### Consensus (after discussion)

**Consensus Label:** partial

**Consensus Notes:** Both annotators agree the PR description is empty while the code contains substantial changes including a new dataset class, trainer function, and integration across multiple files, making it impossible to understand the changes from the description alone.

---

## 🔖 TAXONOMY CLASSIFICATION SECTION (fill only if PR is partial or misaligned)

### Failure Type

**Category (select one):**
- [ ] **Scope Understated**: Description understates or omits significant changes.
- [ ] **Other/Mixed**: Multiple inconsistency types present simultaneously, or inconsistencies that don't fit cleanly into other categories.
- [x] **Placeholder/Incomplete Description**: Description uses generic, boilerplate, or placeholder text that doesn't describe actual changes.
- [ ] **Phantom Changes**: Description claims changes were made, but no files were actually modified (zero files changed).
- [ ] **Task Type Mismatch**: Description claims one task type (e.g., "fix") but code changes indicate a different task type (e.g., feature addition).
- [ ] **Scope Overstated**: Description exaggerates or overstates the scope or impact of changes.
- [ ] **Incorrect Claims**: Description makes specific factual claims about implementation that don't match the actual code changes.
- [ ] **Stale/Unrelated Description**: Description appears to be copied from a different PR or is completely unrelated to the actual code changes.

**Failure Evidence (describe the inconsistency):**

The PR description is completely empty, providing no information about the changes, while the code implements a substantial feature adaptation: adding CBIS-DDSM dataset support through a new dataset class, trainer function, configuration updates across multiple files, and README documentation updates.

---

## ✅ Annotation Complete?

Once the ANNOTATION SECTION and TAXONOMY CLASSIFICATION SECTION above are complete, move this file from `unannotated/` to `annotated/`.
