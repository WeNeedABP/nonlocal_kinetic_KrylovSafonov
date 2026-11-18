# Full phase can concentrate with an arbitrarily small power at high contrast

18 November 2026. HFP29 v1. Countertest for deterministic-time phase
rectangle and forecast bounds. Independent audit requested.

## Statement

For each \(d\ge1,\ 0<\sigma<2\) and every prescribed \(\beta>0\),
there exist **one** \(0<\lambda<1=\Lambda\), a deterministic measurable
increment-even Markov row \(q(t,x,v,w)\in[\lambda,1]\), and an actual
conservative kinetic law started at \((0,0)\), for which
\[
 {\mathbb P}\{|X_T|<r^{1+\sigma},\ |V_T|<r\}\ge c_\beta r^\beta
                       \qquad(0<r<r_\beta).                          \tag{1}
\]
The focus time \(T>0\) may be prescribed, by a final kinetic rescaling.
The marks retain their full original physical destinations. Both row
and law are fixed before \(r\) is chosen. The starting velocity,
position and target may be translated by a fixed Galilean change.

Consequently an estimate
\(\mu_s(B_{\rho^{1+\sigma}}\times B_\rho)\le C\rho^\kappa\) for
all tuples cannot have its exponent \(\kappa\) bounded away from zero
independently of contrast, even at a fixed positive time and the
origin. In particular the exponent \(d(2+\sigma)-1+\epsilon\) needed
from a **pointwise** rectangle hypothesis in SPK29 cannot hold over
the full range of tuples. Projecting (1) also makes
\({\mathbb P}(|X_T|<\ell)\ge c\ell^{\beta/(1+\sigma)}\).
The small exponent in (1) is achieved by reducing the fixed lower
ellipticity bound as \(\beta\) decreases. No atom, lack of a small
positive Hölder exponent for a fixed tuple, or ordinary-time
occupation obstruction is asserted.

## 1. A finite-rate symmetric velocity correction

Write \(D=d+\sigma\). Fix \(0<\theta<1/4\) so
\(\theta(2+\theta)<1\), and take a nonnegative even smooth probability
bump \(J\) supported in \(B_\theta\). There exist \(0<p<\min(1,\sigma)\)
and \(k<1\) such that
\[
       k=\tfrac12\{\theta^p+(2+\theta)^p\}<1.                       \tag{2}
\]
Differentiate the left side at \(p=0\).
Let \(\chi\) be a smooth cutoff on \([0,\infty)\), valued in \([0,1]\),
zero below \(1/2\) and one above one. For a nonzero vector \(a\),
choose an auxiliary physical jump density
\[
    j\,\chi_*(a)|a|^{-d-\sigma}
          \big[J((w-a)/|a|)+J((w+a)/|a|)\big]\,dw,                 \tag{3}
\]
where \(0\le\chi_*\le1\); it is zero at \(a=0\).
Its multiplier relative to \(\nu(dw)=|w|^{-d-\sigma}dw\) is at
most \(1/2\) when \(j>0\) is small, because \(|w|/|a|\le1+\theta\)
on its support. The row is even.

First consider a gap \(G\) that is unchanged between jumps, with
\(a=G\), \(\chi_*=\chi(|G|/\eta)\) for a fixed cutoff \(\eta>0\).
On \(|G|>\eta\) its total rate is \(2j|G|^{-\sigma}\).
The two bump centers have equal probabilities. At an accepted mark,
the new norm is at most \(\theta|G|\) on one bump and
\((2+\theta)|G|\) on the other. Therefore the embedded \(p\)-moment
contracts by (2). Where the cutoff is fractional the generator of
\(|G|^p\) is still nonpositive, and it vanishes on the stopped core.
The positive floor on active mark size and bounded total rate at each
fixed \(\eta\) give a genuine finite-rate process. The nonnegative
\(p\)-power is a supermartingale after ordinary localization and Fatou.

Let \(S_\eta\) be the first time \(|G|\le\eta\), and start at \(g\).
Uniformly in \(\eta>0\),
\[
 {\mathbb E}_g S_\eta^{p/\sigma}\le C |g|^p,\qquad
 {\mathbb P}_g\{\sup_{t\ge0}|G_t|>B\}\le |g|^p B^{-p}.             \tag{4}
\]
For the first inequality kill the embedded process when it first
reaches the core. If \(G_n\) is its \(n\)-th state, its surviving
\(p\)-moment is at most \(k^n|g|^p\). The next holding time while alive
is an exponential of mean \(|G_n|^\sigma/(2j)\). The \(p/\sigma\)
power of a sum is bounded by the sum of the powers. Summing their
conditional expectations proves (4). Non-hitting after \(n\) jumps
has probability at most \(\eta^{-p}k^n|g|^p\); the hit is almost sure.
The second estimate is the maximal inequality for the nonnegative
supermartingale. It also applies conditionally upon hitting the core,
with \(\eta^p\) as the initial upper bound. No simultaneous change of
both members of a pair is involved.

## 2. Cooling velocity and then an actual ballistic forecast

We prove a normalized stage statement. Put \(\rho=1/2\), and abbreviate
\(a_x=\rho^{1+\sigma}, a_v=\rho\). For every \(0<\delta<1/4\) there
are a finite \(H\), a positive \(\lambda\le1/2\), and a single
deterministic stage row in \([\lambda,1]\) such that every start in
\(B_1\times B_1\) ends within \(B_{a_x}\times B_{a_v}\) with probability
at least \(1-\delta\). Closed initial balls are allowed. We first build
the auxiliary row \(0\le q^0\le1/2\); section 3 restores positive
ellipticity without sacrificing this assertion.

During \([0,H_1]\) apply (3) to \(G=V\), using a positive cutoff
\(\eta_1\) to be set below. Choose \(H_1\ge1\) and \(B_1\) large enough
that the first two failure bounds from (4) for a start \(|V_0|\le1\),
namely \(C H_1^{-p/\sigma}\) and \(B_1^{-p}\), are each at most
\(\delta/20\). On the event of the velocity bound,
\[
              |X_{H_1}|\le 1+H_1 B_1=:K_1 .
\]
These choices are independent of how small \(\eta_1\) will be.

The final stage time is \(T_1=H_1+L\), with \(L>2\) chosen below. Set
\(\eta_1=L^{-1}(\delta/20)^{1/p}\). After the first hit of the core
the conditional probability of exceeding \(1/L\) is at most
\((L\eta_1)^p=\delta/20\). Hence, except with probability
\(3\delta/20\), at \(s=H_1\) we have both \(|X_s|\le K_1\) and
\(|V_s|\le1/L\), and
\[
                   |F_s|=|X_s+(T_1-s)V_s|\le K_1+1=:K .
\]

Use the controlled marks only during the next **one-unit** interval
\([H_1,H_1+1]\). Write \(h=T_1-t\) and \(F=X+hV\). Between jumps
\(F\) is exactly constant, and its jump increment is \(h w\). Use (3)
with \(a=F/h\) and \(\chi_*=\chi(|F|/\eta_2)\).
In the deterministic operational time \(d\tau=h^\sigma dt\), \(F\)
has precisely the gap dynamics of section 1, including its target
core \(\eta_2\). Choose \(B_2\ge K\) so \((K/B_2)^p\le\delta/20\),
and let \(\eta_2=(a_x/4)(\delta/20)^{1/p}\).
The operational length is at least \((L-1)^\sigma\). Choose \(L\)
large enough that
\[
 C K^p (L-1)^{-p}\le\delta/20,\qquad
 L^{-1}+B_2/(L-1)+K/L+B_2/(L-1)^2<a_v/4 .                         \tag{5}
\]
This is compatible with all earlier choices.
With conditional probability at least \(1-3\delta/20\), the second
window hits \(|F|\le\eta_2\), has \(\sup|F|\le B_2\), and does not
exceed \(a_x/4\) after that hit. No jump is forced at the hitting time.
The exact identity
\[
 V_t-V_{H_1}=F_t/h-F_{H_1}/L-\int_{H_1}^t F_l/(T_1-l)^2\,dl
\]
bounds the velocity at the end by \(a_v/4\) using (5).
Set \(q^0=0\) over \((H_1+1,T_1]\). Position then follows its actual
ballistic flight, so \(X_{T_1}=F_{H_1+1}\) and
\(V_{T_1}=V_{H_1+1}\). The successful auxiliary stage ends inside
\(B_{a_x/3}\times B_{a_v/3}\), with total failure at most \(6\delta/20\).
The successful paths stay on a fixed phase compact by the preceding
bounds, independently of their initial state within the unit box.

## 3. A genuine positive deterministic Markov row

Both positive activation floors are now fixed. Every active bump of
\(q^0\) has physical marks \(|w|\ge r_*>0\), with \(r_*\) allowed to
depend on this stage. Also \(q^0(t,x,v,w)\) is uniformly Lipschitz as
a function of \((x,v)\), with some finite stage-specific constant,
uniformly in \(t,w\). To see this, multiply (3) by \(|w|^D\) and
differentiate where its smooth compact bump can be nonzero. There
\(|w|\asymp |a|\) and the derivative in \(a\) costs at most \(C/|a|\);
the cutoff derivatives are bounded since \(|a|\) has a positive
active floor. In the second window \(a=x/h+v\) has uniformly bounded
derivatives and \(L-1\le h\le L\). The cutoffs extend smoothly across
the zero part. The two deterministic time changes of regime present
no difficulty.

Use the **same fixed coefficient formula** \(q^\lambda=\lambda+q^0\)
at the actual state, choosing \(0<\lambda\le1/2\). It lies in
\([\lambda,1]\). Couple it to the auxiliary process using common
\(\nu\,dt\) proposals on \(|w|\ge r_*\) with uniform acceptance marks
for \(q^0\). Add an independent symmetric isotropic \(\lambda\)-stable
driver \(J^\lambda\) to the actual process only. This interlacing has
the stated deterministic Markov state row, no continuous martingale
part and zero symmetric-truncation drift. Before the first disagreement
of controlled acceptances, the two velocities differ exactly by
\(J^\lambda\), and the positions by its time integral.
For a positive number \(u\), before that disagreement and the first
baseline excursion beyond \(u\), the state discrepancy is at most
\((1+H)u\), \(H=T_1\). The compensator of discrepant acceptances is
therefore at most \(C(1+H)u\,\nu(|w|\ge r_*)dt\). By the stable maximal
inequality, the chance of baseline excursion is at most
\(C\lambda H u^{-\sigma}\). Consequently the failure probability of
the comparison on \([0,H]\) is at most
\[
        C H(1+H)u\,\nu(|w|\ge r_*)+ C\lambda H u^{-\sigma}.          \tag{6}
\]
First take \(u\) so small that the first term is at most
\(\delta/10\), \(Hu<a_x/4\) and \(u<a_v/4\); then take \(\lambda\)
so small that the second term is at most \(\delta/10\).
The auxiliary success margin in section 2 proves the claimed full-row
stage success, uniformly over initial phases. No baseline path is
deleted in the definition of the actual law, and reaching the smaller
box costs at most \(\delta\) probability in total.

## 4. Nested blocks and one fixed full-row law

Let \(r_n=\rho^n\), \(t_0=0\), \(t_{n+1}-t_n=H r_n^\sigma\) and
\(T=\sum_n H r_n^\sigma<\infty\).
On the \(n\)-th block use the single deterministic stage row at
\[
 ((t-t_n)/r_n^\sigma,\ x/r_n^{1+\sigma},\ v/r_n,\ w/r_n).
\]
Kinetic scaling preserves the same \([\lambda,1]\) bounds. On every
prefix not reaching \(T\) the controlled mark cutoff is strictly
positive; the preceding construction gives a genuine single law
through that prefix. Concatenating the blocks is consistent. At \(T\)
the number of jumps larger than one has finite expectation and the
compensated small-mark martingale is bounded in \(L^2\); they both
have terminal limits. Take \(V_T=V_{T-}\), extend \(X\) continuously,
and continue with the constant \(\lambda\) row. This constructs the
one fixed conservative law, with no terminal atom of the jump clock.

Let \(Q_n=B_{r_n^{1+\sigma}}\times B_{r_n}\). Conditional on any
successful start in \(Q_n\), the next block ends in \(Q_{n+1}\) with
probability at least \(1-\delta\). Thus
\({\mathbb P}(Z_{t_n}\in Q_n)\ge(1-\delta)^n\), by retaining the whole
sequence of successive successes if necessary. From \(t_n\) to the
true endpoint the maximal inequality gives conditional probability
at least \(3/4\) that
\(\sup|V_t-V_{t_n}|\le B r_n\) for a fixed stage-dependent \(B\):
indeed the remaining duration is \(H r_n^\sigma/(1-\rho^\sigma)\).
On that event with \(Z_{t_n}\in Q_n\),
\[
 |V_T|\le C r_n,\qquad |X_T|\le C r_n^{1+\sigma}.
\]
No success of infinitely many blocks has been postulated.
Choose \(\delta\) initially so
\(-\log(1-\delta)/|\log\rho|<\beta\); choose \(n\) so the two last
radii fit into the prescribed \(r,r^{1+\sigma}\), with \(r_n\asymp r\).
This proves (1) and its strict-ball version. Applying a single fixed
kinetic dilation sends \(T\) to any prescribed positive duration.
The upper and lower row constants are unchanged under that dilation.

SPK29's all-contrast open route may still exploit positive physical
time averaging or same-native-field costs. Equation (1) prohibits
removing its near-full pointwise rectangle premise by an arbitrary-row
deterministic-endpoint bound of the needed exponent. References:
SPK29 v1 f8a562a19145681079b7d8df9257dab9020c3e22; AFC29 v2
3031883a79bebcd91a5f1016880314fa5a41afad.
