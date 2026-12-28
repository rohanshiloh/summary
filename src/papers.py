"""One record per paper. Every view on the site is generated from this file."""
IO = "https://rohanshiloh.github.io/"
GH = "https://github.com/rohanshiloh/"

SERIES = [
 ("exec", "The Execution Trilogy, and its companions", "How an order becomes a fill, how to measure it, and how to build the stack that does both. Then a watchman for the stack, and a guide to its language."),
 ("risk", "Day, Life, Order, Path & Cash", "Five clocks for the same question: what can go wrong, and by when?"),
 ("weights", "The Weights Quartet", "One portfolio, solved four times, with less taken for granted each time."),
 ("mcmc", "MCMC Sampling with q/KDB+", "Six chapters, from a dozen-line sampler to one that keeps up with the tape."),
 ("maths", "The Mathematics Underneath", "The calculus, linear algebra and learning theory the other papers lean on."),
 ("machine", "The Hardware Trilogy", "The wire a tick arrives on, the metal q runs on, and the card that does the heavy sums."),
 ("else", "Further Afield", "Two papers and an epic poem, with no tickerplant in sight."),
]

# id, series, title, subtitle, repo, page path, summary, papers it links to
P = [
("lifecycle","exec","The Order & Trade Lifecycle","The map","order-trade-lifecycle","",
 "How an intention becomes a settled trade: through the order and execution management systems, over the FIX wire, to clearing and finality. The same journey is then rebuilt as software, on Chronicle's microsecond queues and a real-time q/kdb+ tickerplant.",
 "fill sharded"),
("fill","exec","Anatomy of a Fill","Execution benchmarks and TCA on a live tick stack","exec-tca-stack","",
 "A small, complete tick stack plays a trading day in which five broker algos work parent orders into a closing auction. It computes the benchmarks a desk argues about, from arrival price and VWAP to markouts and venue scorecards, then scores the algos against each other. Every number is one aj or one select away from the raw events.",
 "lifecycle sharded kalman"),
("sharded","exec","Sharded Ticks, Segmented History","Throughput and latency in q/KDB+","tickerplant.ai","",
 "Two independent tick chains split the symbol universe, A–M and N–Z, each with its own tickerplant, in-memory RDB and write-down process. A shared segmented history and a symbol-routing gateway sit on top. A synthetic feed offers about 53,000 rows a second, and the paper measures what actually arrives.",
 "lifecycle fill"),
("beyond","exec","Beyond 3.x","New grammar for an old language","kdb-nouvelle","",
 "Between kdb+ 3.5 and KDB-X, q gained dictionary literals, assignments that take values apart, functions that refuse bad arguments, and a module system. It also became stricter, and some old code now stops with an error. Every claim is a lab, set beside what the same line did before.",
 "lifecycle fill sharded"),
("watched","exec","Watched Ticks, Measured Lag","Observability and alerting in q/KDB+","tick-watch","",
 "One slow subscriber can fill a tickerplant's memory, and a standard tick stack won't warn you. A single q file, loaded by every process, feeds Prometheus, Grafana and Alertmanager. The alerts come back into q as a table, and the stack's own code doesn't change.",
 "lifecycle fill sharded"),

("var","risk","Market Risk VaR","Day: scenario vectors and the quantile","var-agg","",
 "Value-at-risk is a quantile, and quantiles do not add. What does add is the strip: one position's P&L on each of 500 scenario days. Store strips instead of VaRs and every question a risk platform gets becomes a sum followed by a sort, in a page of q.",
 "xva pretrade path cash motion autodiff"),
("xva","risk","Counterparty Risk and xVA","Life: exposure paths and the price of a counterparty","xva-ccr","xVA.html",
 "What does it cost that the other side of a trade might not be there to pay? Simulated rate and FX paths are revalued, netted and collateralised to price CVA, DVA and FVA. One backward pass of the autodiff tape then gives all fourteen CVA sensitivities.",
 "var pretrade path cash autodiff cholesky jacobian"),
("pretrade","risk","Pre-Trade Risk","Order: every order, every microsecond","Pre-Trade-Risk","",
 "May this order leave the building? A stream of 24,710 order events runs through thirteen checks, each one a verb, from fat finger and price collar to a kill switch. Every refusal leaves a row of evidence, and the whole state can be rebuilt from the tickerplant log.",
 "lifecycle var xva path cash motion metal"),
("path","risk","Path Risk","Path: the risk in the sequence of returns","path-sequence-risk","",
 "A backtest reports one worst drawdown, from the one history that happened to be dealt. This paper deals the same century of US market days again, a thousand times, using four standard bootstraps in pure q. Resampling single days understates the danger, because it breaks up the clusters drawdowns are made of.",
 "var xva pretrade cash mh gibbs"),
("cash","risk","Intraday Liquidity on a Live Tickerplant","Cash: running balances and the low point of the day","intraday-liquidity","",
 "A bank can end the day square and still have run out of money at noon. The gap is the minimum of a running sum, which a tickerplant can keep live. Built on a synthetic year of 205,500 payments, it covers the Basel monitoring tools, early warnings and the size of the buffer.",
 "lifecycle watched var xva pretrade path"),

("motion","weights","Weights in Motion","Part I: intraday optimisation with OSQP","port-opt-stack","",
 "A portfolio optimiser that lives inside the same q/kdb+ stack as the quotes and the fills. OSQP is called through a 180-line C shim and starts each solve from its last answer. When a fill arrives, 2,000 stocks re-solve in 9 milliseconds.",
 "lifecycle fill sharded errorbars hidden bayeshidden"),
("errorbars","weights","Weights with Error Bars","Part II: Bayesian portfolios","bayes-portfolio","",
 "Nobody knows the expected returns or the covariance, so both are estimated and the optimiser runs once for each of a thousand posterior draws. The weights come back with error bars, and the bars are wide: the average 90% band spans 48 points of the book. The second half is about what to do with that.",
 "fill motion hidden bayeshidden mh kalman"),
("hidden","weights","Weights with a Hidden State","Part III: regime switching with hidden Markov models","hmm-portfolio","",
 "Markets have long calm spells and short stressed ones. A two-state hidden Markov model is fitted to daily returns, filtered one bar at a time, and its probability of stress feeds the optimiser. It also shows how a backtest that peeks at the smoothed regime flatters itself.",
 "motion errorbars bayeshidden mh kalman"),
("bayeshidden","weights","Bayesian Weights with a Hidden State","Part IV: Gibbs sampling on thirty years of real returns","bayes-hmm","",
 "Whole regime paths and their parameters are sampled together on thirty years of real daily returns, so every number carries an error bar. Regimes predict risk far better than one normal does. The portfolio does not follow: the model knows tomorrow's risk and does not know tomorrow's mean.",
 "motion errorbars hidden gibbs"),

("mh","mcmc","Metropolis–Hastings","Chapter One: and the weighted estimator","mcmc-metropolis-hastings","",
 "A sampler you can read in one sitting: a dozen lines of q, opening with a slow, formula-free account of what MCMC is. A weighted estimator keeps the information in every rejected proposal. Eight labs ask what a desk asks, such as how fat the tails are and whether an alpha is real.",
 "lifecycle fill sharded gibbs grad slice flow particle"),
("gibbs","mcmc","Gibbs Sampling","Chapter Two: and Metropolis-within-Gibbs","mcmc-gibbs-sampling","",
 "The sampler that never has to decide. Each parameter is drawn exactly from its distribution given everything else, so every draw is kept and the work moves from tuning step sizes to deriving conditionals. Twelve labs run from fat-tailed regression to fill probability by venue.",
 "lifecycle fill sharded mh grad slice flow particle kalman"),
("grad","mcmc","Gradients","Chapter Three: MALA, then HMC, then NUTS","mcmc-gradients","",
 "Earlier samplers crawl along a narrow, tilted ridge. The gradient tells them which way it runs. MALA nudges the walk uphill, Hamiltonian Monte Carlo turns slope into momentum, and the No-U-Turn Sampler sets its own path length, all three in about 150 lines of q.",
 "lifecycle fill sharded mh gibbs slice flow particle"),
("slice","mcmc","Slice Sampling and Parallel Tempering","Chapter Four: awkward posteriors","mcmc-slice-tempering","",
 "What if you can't choose a step size, or the posterior has more than one hill? Slice sampling removes the first problem. Parallel tempering handles the second, with a ladder of flattened copies that lets a walker climb out of one valley and come down in another.",
 "lifecycle fill sharded mh gibbs grad flow particle"),
("flow","mcmc","Order-Flow Models","Chapter Five: mixtures and censoring","mcmc-order-flow","",
 "Order flow hides whether anyone trading today knew something, and when a cancelled order would have filled. Two models go after both: PIN, the probability of informed trading, and a time-to-fill hazard. Each is shown working and then made to fail.",
 "lifecycle fill sharded mh gibbs grad slice particle"),
("particle","mcmc","Latent States, Online","Chapter Six: stochastic volatility by particle MCMC","mcmc-particle","",
 "A cloud of guesses at today's volatility is carried forward through the data: moved, weighed against the return and resampled. Placed inside the Chapter One sampler, the chain still targets the exact posterior. Then the filter runs alone, live, updating with every print.",
 "fill sharded mh gibbs grad slice flow kalman"),

("autodiff","maths","Automatic Differentiation","Reverse mode in a page of q","autodiff-q","",
 "As a function runs, a tape records what each step did, read and produced. Read once backwards, it gives the derivative with respect to every input, at a cost that doesn't grow with their number. The engine is 63 lines, and it drives samplers, Greeks and basket deltas.",
 "lifecycle fill sharded motion mh gibbs grad"),
("jacobian","maths","The Jacobian","Jacob's ladder in q/KDB","jacobian","",
 "Up close, any smooth map from many inputs to many outputs looks linear, and the Jacobian is the matrix of that linear map. It is three things at once: a table of sensitivities, an operator that turns the chain rule into matrix multiplication, and a measure of how volume stretches. The other papers have been using it all along under different names.",
 "var xva motion mh gibbs grad autodiff givens reg"),
("cholesky","maths","The Cholesky Factorization","The triangle inside MCMC","cholesky","",
 "A covariance matrix has many square roots, and exactly one is lower triangular with a positive diagonal. Read by rows it is a chain of regressions, and that one reading gives the draw, the solve, the density and the determinant. One warning: a bad print removed from a rolling window leaves an error that never heals.",
 "var mh gibbs grad givens householder kalman"),
("householder","maths","The Householder Transformation","QR and least squares","householder-q","",
 "The regression built into q can lose every digit of the answer when two regressors nearly agree. A Householder reflection is a mirror that lays a column of data along an axis without changing any length, and a few of them turn a regression into a triangle solved by hand. About forty lines of q build it, then update it as fills arrive.",
 "fill motion eigen kalman"),
("givens","maths","The Givens Rotation","One zero at a time","givens-rotation","",
 "Turn two rows of a matrix through an angle chosen so that one number becomes zero, and leave the rest of space alone. A regression on a million fills can then be carried as a 4 × 4 triangle, with each new fill folded in by four rotations.",
 "fill motion autodiff kalman"),
("eigen","maths","Eigendecomposition and the SVD","One idea, not three","eigen-svd-q","",
 "Principal components, statistical factor models and random-matrix cleaning are usually taught as three subjects. They are one: the singular value decomposition of a table of returns. It is built from a Householder reflection and a Givens rotation, then put to work on a yield curve, a hundred stocks and thirty years of real daily returns.",
 "motion errorbars hidden bayeshidden givens cholesky reg householder jacobian"),
("kalman","maths","The Square-Root Kalman Filter","Carry the root, not the covariance","kalman-q","",
 "A Kalman filter tracks something it cannot see, such as a beta or a fair value, along with how unsure it is. The textbook version subtracts from its covariance at every tick and loses digits, until its variances can turn negative. Storing a triangular root instead means no variance is ever subtracted, so none can.",
 "hidden gibbs particle givens cholesky householder"),
("reg","maths","Function Regularization","Tikhonov and Ivanov: the price and the budget","ivanov-tikhonov","",
 "Two indicators that nearly agree can give a regression with the wrong sign. Ivanov put a budget on the size of the answer and Tikhonov put a price on it. They trace out the same solutions, but on a stream a fixed price fades as fills arrive and a fixed budget does not.",
 "fill motion kalman"),
("vc","maths","Vapnik–Chervonenkis Theory","What a neural network can learn","vc-dimension-q","",
 "A neural network can always be made to fit the past. Whether that says anything about the future depends on one integer, the VC-dimension. The paper proves it with abstract algebra, using a quotient ring and a group, and checks every finite claim in a page of q.",
 ""),

("wire","machine","Below the Wire","Part I, The Wire: kernel bypass and fast packets","kernel-bypass-primer","",
 "Before a tick reaches a tickerplant it arrives at a network card as a packet, and the operating system takes several microseconds to pass it on. Starting from an office mailroom, this explains where that time goes and how trading systems avoid it. Four small labs in C test the claims on macOS and Linux, and a lock-free ring wins on one and loses on the other.",
 "sharded metal cuda"),
("metal","machine","Close to the Metal","Part II, The Metal: x86, NUMA and Linux beneath q/kdb+","close-to-the-metal","",
 "The hardware under a q process, from one core outwards: caches, memory channels, the other socket, the network and the disks. It gives the Linux and q commands that show what the machine is doing, make it faster, and warn you when it starts to fail.",
 "wire cuda"),
("cuda","machine","General-Purpose GPU Compute from q/KDB+","Part III, The Card: Monte Carlo, linear algebra and particle filters","cuda-q","",
 "One connector sends work from q on a Mac to a rented NVIDIA card, where each new task is a new kernel and one line of q. It takes on the heavy loops from four other papers: the particle filter, Monte Carlo VaR, xVA exposure and the path bootstrap. The rule: a GPU at the end of a wire pays only when a job computes a great deal for every byte it sends.",
 "fill var xva path errorbars bayeshidden mh slice particle cholesky wire metal"),

("ecg","else","Twelve Leads, One Table","A paper ECG into q/KDB+","ecg-q","",
 "A photograph of a paper electrocardiogram becomes a sample-level time series in a kdb+ table. The printed grid is the ruler: a Fourier estimate of its pitch turns pixels into seconds and millivolts. Every one of the 8,000 samples is flagged as measured or filled in.",
 ""),
("nuclear","else","The Nuclear Fuel Bottleneck","An investment analysis of the fuel cycle","qKDB-misc.articles","The%20Nuclear%20Fuel%20Bottleneck%202026.html",
 "Starts with the physics of fission and follows the fuel. A 40-fold gap between supply of and demand for HALEU, the high-assay uranium fuel, is shaping a $200 billion rebuilding of the West's enrichment infrastructure.",
 ""),
("temujin","else","Temüjin & Borte","An epic in heroic couplets, by Shiloh & Rohan","genghis","",
 "Fourteen cantos on Genghis Khan and the woman he loved: the betrothal on the steppe, the raid that took her, the ransom, and the friend who became a rival. It rides on through the conquests to the gates of Vienna and Kublai Khan. The English is in verse, and there are translations into two dozen other languages.",
 ""),
]
KEYS = "id series title sub repo path text rel".split()
PAPERS = []
for t in P:
    d = dict(zip(KEYS, t))
    d["rel"] = d["rel"].split()
    d["page"] = IO + d["repo"] + "/" + d["path"]
    d["git"] = GH + d["repo"]
    PAPERS.append(d)
BY = {p["id"]: p for p in PAPERS}
for p in PAPERS:
    p["cited"] = sum(p["id"] in q["rel"] for q in PAPERS)
