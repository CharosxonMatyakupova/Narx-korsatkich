<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Noutbuklar</title>
    <style>
        body{
            font-family: Arial, sans-serif;
            display:flex;
            justify-content:center;
            margin-top:50px;
        }
        .box{
            background:green;
            padding:20px;
            border-radius:10px;
            display:flex;
            gap:20px;
        }
        .card{
            background:white;
            padding:10px;
            border-radius:8px;
            text-align:center;
            width:180px;
        }
        .card img{
            width:100%;
            height:120px;
            object-fit:cover;
        }
        .price{
            font-size:20px;
            font-weight:bold;
            margin:100px 0;
        }
        button{
            background:green;
            color:white;
            border:none;
            padding:10px 15px;
            border-radius:5px;
            cursor:pointer;
        }
    </style>
</head>
<body>
    <div class="box">
        <div class="card">
            <img src="Screenshot_20260615_225810_Gallery.jpg" alt="Noutbuk">
            <div class="price">7 500 000 so'm</div>
            <button>Sotib olish</button>
        </div>
        <div class="card">
            <img src="Screenshot_20260615_225823_Gallery.jpg" alt="Noutbuk">
            <div class="price">8 900 000 so'm</div>
            <button>Sotib olish</button>
        </div>
        <div class="card">
            <img src="Screenshot_20260615_225852_Gallery.jpg" alt="Noutbuk">
            <div class="price">10 200 000 so'm</div>
            <button>Sotib olish</button>
        </div>
    </div>
</body>
</html>