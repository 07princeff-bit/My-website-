<!DOCTYPE html>
<html>
<head>
    <title>Trading Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body{
            margin:0;
            font-family: Arial, sans-serif;
            background:#0d1117;
            color:white;
        }
        header{
            background:#161b22;
            padding:15px 30px;
            display:flex;
            justify-content:space-between;
            align-items:center;
        }
        header h2{ color:#58a6ff; margin:0; }
        nav a{
            color:white;
            margin-left:20px;
            text-decoration:none;
        }
        .hero{
            text-align:center;
            padding:60px 20px;
        }
        .cards{
            display:flex;
            gap:20px;
            justify-content:center;
            flex-wrap:wrap;
            padding:20px;
        }
        .card{
            background:#161b22;
            padding:20px;
            border-radius:10px;
            width:250px;
            text-align:center;
        }
        .up{ color:#00ff9d; }
        .down{ color:#ff4d4d; }
        iframe{
            width:100%;
            height:420px;
            border:none;
            margin-top:30px;
        }
    </style>
</head>
<body>

<header>
    <h2>Prince TradeUI</h2>
    <nav>
        <a href="#">Home</a>
        <a href="#">Markets</a>
        <a href="#">Contact</a>
    </nav>
</header>

<section class="hero">
    <h1>Professional Trading Style Website</h1>
    <p>Dark theme • Market colors • Live chart</p>
</section>

<div class="cards">
    <div class="card">
        <h3>BTC / USDT</h3>
        <p class="up">$68,245 ▲</p>
    </div>
    <div class="card">
        <h3>ETH / USDT</h3>
        <p class="down">$3,245 ▼</p>
    </div>
    <div class="card">
        <h3>BNB / USDT</h3>
        <p class="up">$612 ▲</p>
    </div>
</div>

<iframe src="https://s.tradingview.com/widgetembed/?symbol=BINANCE:BTCUSDT&interval=60&theme=dark"></iframe>

</body>
</html>
