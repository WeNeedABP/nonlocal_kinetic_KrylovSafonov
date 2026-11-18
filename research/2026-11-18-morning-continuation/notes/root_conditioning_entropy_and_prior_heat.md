# Path conditioning paid by its entropy on the original prior heat equation

**CHB29 v1, 18 November 2026.** Two genuine conditional experiments
can be used in the paired Brier current, including conditioning on
entire future survival. A correction is necessary because conditioning
need not preserve increment-evenness. Its total cost below is the
relative entropy of the actual trajectory likelihood, without a
terminal-width amplification at fixed prior.

## Conditional density and the physical compensator

Fix a finite time interval and two original probability laws \(P_i\)
on genuine kinetic paths, with their marked-filtration histories and
all \(k\) genuine physical block axes. In each conditional color,
the reference rows \(q_i(t,w)\in[\lambda,\Lambda]\) are predictable
and increment-even; each mark measure is \(\nu(dw)=|w|^{-d-\sigma}dw\).
The phase has its original flight and no continuous martingale part.
The two original laws can include independent copies within a color.
Let \(C_i\) be any event in the terminal history with probability
\(p_i>0\), and \(Q_i=P_i(\cdot\mid C_i)\). This may couple the copies.
Write \(D_t=E_{P_i}[1_{C_i}/p_i\mid{\cal F}_t]\) temporarily in one
color. It is a bounded nonnegative càdlàg martingale.

On the original physical jump compensator define \(Y(t,w)\) by
predictable projection of the actual postjump density \(D_t\)
relative to \(D_{t-}\). More explicitly, the measure of original
mark records weighted at receipt by \(D_t\) has density
\(D_{t-}Y(t,w)\) relative to the original predictable record measure.
A nonnegative martingale stays zero after it reaches zero. Predictable
prestates with \(D_{t-}=0\) carry no weighted records, by conditional
compensation or by localization at positive lower cutoffs and
monotonicity. On that null part set \(Y=1\). The change in the
expectation of any time-dependent smooth free-phase test, beyond
its ordinary original generator integrated against \(Q_i\), is
\[
 E_{P_i}\int D_{t-}q_i(t,w)(Y(t,w)-1)
     [\varphi(Z_{t-}+L_t^j w)-\varphi(Z_{t-})]\,d\nu\,dt,            \tag{1}
\]
summed over actual block \(j\). This follows from the product formula
for \(D\varphi(Z)\). The continuous quadratic covariation vanishes.
The predictable transport compensation in the reference generator
is unchanged in (1); writing the new row as drift-free and even
would omit the first-order part of this actual correction.

Put \(\Phi(y)=y\log y-y+1\), with \(\Phi(0)=1\), and let \(e_i(dt)\)
be the sum over blocks of the positive measures
\[
          E_{P_i}\int D_{t-}q_i(t,w)\Phi(Y(t,w))\,d\nu\,dt .
\]
Then
\[
                   e_i([t_0,t_1])\le\log(1/p_i).                    \tag{2}
\]
Apply the convex martingale change-of-variable formula to
\(F(x)=x\log x\), first using \((x+\epsilon)\log(x+\epsilon)\).
Its positive jump remainders at physical marks cost at most
\(E F(D_{t_1})-E F(D_{t_0})\le\log(1/p_i)\), because \(E D=1\)
and the terminal density is \(1_{C_i}/p_i\). The continuous and
other marked remainders have a nonnegative sign. Conditional Jensen
at each physical record bounds the remainder below by
\(D_{t-}\Phi(Y)\); Fatou justifies the limit. This argument still
works if the filtration has other martingales. Simultaneous physical
marks on different blocks must have zero original probability, as
for the product laws used here. Formula (1) passes from finite
annuli by the bound \(|Y-1|\min(1,|w|)\le
C[\Phi(Y)+\min(1,|w|^2)]\), using (2).

## Bounded Brier slopes and the prior heat equation

Use the actual physical-horizon observation \(K_{t,T}\) of TKH29
at positive floors \(h=T-t\). Its deterministic reference subtraction
has a strictly positive residual floor \(\ell\) and its bounded
small-shift log ratio is the hypothesis of PBS29. Observe the
\(Q_i\) phases with the independent tensor kernel, writing \(x,b\)
for their output densities including the respective factors \(1,e^a\).
Set \(P=x+b,\ u=b/P,\ U=u(1-u)\), and
\(\mathcal B(t,a)=\int P U\). These densities use the conditioned
population in both coordinates.

At each frozen current input use PBS29 on the reference part
\(q_i\), disintegrated using these same \(Q_i\) senders. Original
predictable \(q_i(t,w)\) itself is still even and bounded on that
input; no evenness is asserted of \(Yq_i\). Its paired physical
current retains \(\ell/2\) times
\(\sum_j\iint P(\delta_j u)^2d\nu\,dy\) and loses at most
\(Ck R^2/(\ell h)\int P U^2\), \(R=\Lambda-\lambda\).
The rest is (1) paired against the actual Brier slopes
\(\beta_0=u^2,\ \beta_1=(1-u)^2\).
Here \(y\) is the latent sender plus its genuinely independent
observation and \(\delta_j\) is its physical axis shift. These
slopes satisfy \(|\delta_j\beta_i|\le2|\delta_j u|\le2\).

For \(0\le d\le1,\,Y\ge0\), each \(\kappa>0\) gives
\[
          2d\,|Y-1|\le \kappa d^2+C_\kappa\Phi(Y).
\]
On \(0\le Y\le2\) use the quadratic lower bound for \(\Phi\)
and Young's inequality. On \(Y>2\), \(\Phi(Y)\ge c|Y-1|\).
Integrate with the actual weighted sender, \(q_i\) and observation
kernel. Taking \(\kappa\) small relative to \(\ell/\Lambda\)
absorbs the squared term in the retained reference production.
This proves, in physical time and with the full receiving corrections,
\[
 d_t\mathcal B(t,a)\ \ge\
 \frac{\zeta}{h}(\partial_{aa}-\partial_a)\mathcal B(t,a)\,dt
                  -C[e_0(dt)+e^a e_1(dt)],                           \tag{3}
\]
where \(\zeta=C_K kR^2/(2\ell)\). We used
\((\partial_a-\partial_{aa})\mathcal B=2\int PU^2\).
Positive-floor cutoff and annulus limits follow as in TKH29 for the
reference part; the newly added negative and absolute integrals
are controlled by the just displayed inequality, (2) and the finite
small-shift Brier square. The conditioned measures are dominated
by \(P_i/p_i\), hence preserve the original localization moments.

Let \(S_v f(a)=E[f(a-v+\sqrt{2v}G)]\) for a standard real Gaussian.
For \(t_0<t_1<T\), \(\tau=\zeta\log[(T-t_0)/(T-t_1)]\), (3) yields
\[
 \mathcal B(t_1,a)\ \ge\
    S_\tau\mathcal B(t_0,\cdot)(a)
       -C\,[\log(1/p_0)+e^a\log(1/p_1)].                            \tag{4}
\]
Both \(1\) and \(e^a\) are fixed by this drifted heat semigroup:
\(E\exp(a-v+\sqrt{2v}G)=e^a\). More explicitly add to \(\mathcal B\)
the cumulative \(C[e_0+e^a e_1]\) after \(t_0\); the result satisfies
the homogeneous supersolution inequality since its added spatial
term is harmonic for \(\partial_{aa}-\partial_a\). Apply positive
heat comparison in the logarithmic clock, then use (2).
This can be done first with smooth tests, time and prior mollification
and Gaussian cutoffs. The allowed growth \(C(1+e^a)\) is integrable
against the Gaussian at each finite clock, as are its derivatives
on tail cutoffs. Original phase paths are stochastically continuous
at deterministic times and absolute continuity of \(Q_i\) preserves
this fact, giving the positive-floor endpoint traces. At zero
contrast take \(S_0\) to be the identity.

For example \(S_\tau\mathcal B(t_0,\cdot)(0)\ge
c(1+\tau)^{-1/2}e^{-\tau/4}\mathcal B(t_0,0)\), by restricting the
tilted normal to \([-1,1]\); on that interval each Brier integrand
is at least \(e^{-1}\) times the zero-prior integrand. Thus (4) pays
the trajectory conditioning by its actual additive entropy. Its
surviving coarse signal can itself decrease exponentially in the
logarithmic width.

## Native scope

One application uses the event in each color that a fixed native
supermajority remains correct on the entire physical strip, with cap
\(r=R_0\alpha\) (fixed \(R_0\), then the prescribed approximation
limit). The OTR29 finite-path bound makes the failure probability
at most a binomial tail with one-block bound \(C/R_0\). The retained
opposite good supports have a fixed separation depending on \(R_0\).
For the TKH observation this gives a superexponentially small fine
error as \(h\downarrow0\) at each fixed \(R_0,k\). Both are genuine
conditional experiments; comparison (4) requires their true
non-even correction. Coarse signal at the scales at which the
separation is effective still has to exceed the actual right-hand
entropy debit. The bounds above do not establish this numerical
or signed comparison at arbitrary contrast. For the different PFC29
choice \(C_i=\{A_{t_f}^i\le K\}\), (2) also applies, but its fine
estimate is a spatial forecast observation with a compact gate. It
cannot be substituted for the full-phase TKH fine face in (4)
without an additional comparison.

Dependencies: PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c;
TKH29 v1 de834fc8372a05a0fb96099c6ce5b2cd486bbc49; OTR29 v2
5780e52b21a7af809adce18deb7db5d09d29389e. No path-law existence
or regularity of an arbitrary original measurable operator is assumed.
