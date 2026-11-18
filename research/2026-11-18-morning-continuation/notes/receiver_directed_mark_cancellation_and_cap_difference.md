# A directed marked cancellation and a neighboring order-statistic denominator

18 November 2026. DMC29 v1. The original receiving Euler term can be combined with the positive current of the same physical mark before estimating its odds. On a finite shell this has a logarithmic price when a positive amount of the rare incoming rate is retained. A family of original qth stops supplies a discrete cap difference in that price.

Fix a positive observation floor and a moving block d. Let x be a conservative dominant subdensity and y_q the original rare subdensity retained while fewer than q individual original failures have occurred, q>=2. All densities refer to the same observer and immutable color histories as in OTR29. For this calculation x may instead be frozen to any full dominant probability component with a genuine physical row. Write r=y_q/x and consider a directed actual mark w from observed sender z to z'=z+D_d w. In these formulas a mark outside the symmetric inner annulus can be counted in its original directed convention. We use a finite, symmetric mark shell, so its original linear compensation vanishes by sender evenness before subtracting the marked deletion.

Denote by a_0 and b_0 the conditional physical sender coefficients of x and y_q. The density of genuine marked qth deletions at this particular w is kappa(z,w)y_q(z) at the observed sender, shifted to the *actual* receiving observed point z'. Here kappa y_q is the observation convolution of the original qth-boundary sender record density q_phys times its true postmark exit indicator; conditional projection on a mark, if needed, gives the same finite measure. Thus 0<=kappa<=b_0. This is only the part produced by that physical jump. Any continuous actual receipt remains separate. If a deterministic matched observer subtracts m(w) on this shell, put a=a_0-m and b=b_0-m. Otherwise put a=a_0,b=b_0. The following minimization assumes a>0 and b-kappa>0. Positivity of b alone does not imply the second condition after common subtraction.

Put A=x^(1-theta)y_q^theta, 0<theta<1, and s=r(z')/r(z). The complete directed gradient current from this mark divided by A is exactly
$$
 (1-\theta)a(s^\theta-1)
 +\theta(b-\kappa)(s^{\theta-1}-1)-\theta\kappa.                     \tag{1}
$$
Indeed the frozen rare part is theta b(s^(theta-1)-1), and the actual postmark deletion removes theta kappa s^(theta-1), including the entire true receiving Euler factor. The dominant part has its original gradient (1-theta) r^theta. No sender bound has been substituted for the terminal value in deriving (1).

Minimizing the two positive arrival powers in s>0 gives s=(b-kappa)/a and the lower
$$
 a^{1-\theta}(b-\kappa)^\theta-[(1-\theta)a+\theta b]
 \ge -[(1-\theta)a+\theta b-a^{1-\theta}b^\theta]
       -\theta a^{1-\theta}b^\theta\log[b/(b-\kappa)].               \tag{2}
$$
The last step uses exp(-u)>=1-u. For the corresponding logarithmic functional int x log(y_q/x), either differentiate (1) at theta=0 (its zeroth directed constant is zero) or test its exact logarithmic gradients to obtain directed integrand
$$
 x[a\log s+(b-\kappa)/s-b]
 \ge x[a\log((b-\kappa)/a)-(b-a)] .                                 \tag{3}
$$
If b-kappa=0 the logarithmic minimum is minus infinity; the affine minimum retains its finite boundary value. If kappa/b<=1-rho, -log(1-kappa/b) is at most (kappa/b)log(1/rho)/(1-rho) by the chord of the convex logarithm. These formulas distinguish a sender-predictable hazard in the *joint* current from bounding the receiving Euler gradient by the same hazard alone.

## A discrete original-cap difference on complete physical shells

On a physical shell with no observer subtraction and original bounds lambda<=a_0,b_0<=Lambda, every y_(q-1) source remains alive after this one mark. A jump in one physical block can create at most one new individual failure. It contributes at least lambda y_(q-1)(z) to the retained rare arrivals before shifting to z'. Therefore
$$
 b_0-\kappa\ge\lambda\,y_{q-1}/y_q .
$$
This holds at each original mark, after conditioning on its observed sender, with all other statuses left intact. The conditional path mass for a qth stop need not be near its unconditional failure probability at this source. On the shell (3) nevertheless gives
$$
 J_q^{\rm shell}\ge
 -C\int_{\rm shell}\int x(z)[1+\log(y_q(z)/y_{q-1}(z))]\,dz\,d\nu(w).    \tag{4}
$$
Assume positive masses and a positive strictly smoothing kernel so the displayed densities are positive and the logs integrable on the chosen floors, as with LTH29 and uniform compact retained mass. If y_j has no positive mass the corresponding adjacent comparison cannot be used. The log ratio itself is nonnegative. For a phase-independent shell of physical rate V and L_q=int x log(y_q/x), (4) implies
$$
 \sum_{q=q_0+1}^{Q} J_q^{\rm shell}
 \ge -C V[(Q-q_0)|x|+L_Q-L_{q_0}] .                                \tag{5}
$$
This is a telescope in the index of original path subpopulations, not an artificial transfer between receiving phases. The right side acquires the number of moving physical axes when the estimate is applied separately to all of them.

A subtraction m(w) is allowed in (1)-(3) only with its literal remaining incoming coefficient. For example, a different declared comparison may independently retain an escape cohort: on the first original qth fatal mark in the selected shell, retain with probability rho and allow that path to continue thereafter. Untriggered and previously escaped cohorts then retain at least a rho fraction of the original physical arrivals on that shell. If m(w)<=rho lambda/2 there, the necessary incoming positive floor holds. This cohort has genuine added paths of terminal mass at most rho times the original shell-trigger mass if that escaping event is the only change from the original stop. Subsequent independent changes require their own accounting. Formula (5) above is stated for the original stops on physical shells, not for an unverified telescope of escape cohorts.

For instance a shell of scaled radii |w|>L h^(1/sigma) has rate C L^(-sigma)/h at a given positive h. With h=T-t, L(z) growing polynomially and ordinary dT integration, the 1/h becomes a logarithmic-age integration in this coefficient. The closer marks, any matched observer subtraction, all continuous receipts, and the remaining physical time and width derivatives must be paid separately in an application. GSR29 controls actual moderate shifts of its particular matched kernel; neither a physical-only shell nor its bound (5) is being silently used as the entire shrinking-observer current.

Sources: OTR29 v2 5780e52b21a7af809adce18deb7db5d09d29389e, matching review d5190ba9f2d942112d2587b01f9521da192aff58; WRD28 v2 ae05db6c8808e79b242e127732bca2763afa2188, matching review 465a503e456e76ba98f1fdfcd69b1327b2c29f91, for the distinction between true mark and sender; GSR29 v1 81c7d911be2bb8988dfb172edb20c00a90ef39c9, matching review 0ded25067d15bf6bcd7f96be89ca06c5ca7a0775, for the mentioned separate translation bound. Equations (1)-(5) are directed identities or lower bounds for the specified full-mark physical components.
