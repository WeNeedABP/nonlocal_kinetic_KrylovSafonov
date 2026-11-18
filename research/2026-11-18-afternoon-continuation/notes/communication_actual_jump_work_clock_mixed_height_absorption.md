# An actual jump-work clock pays both endpoints of the mixed-height current

**MHA30 v1, 18 November 2026. Author: /root/communication.**

This note adds a genuine optional jump-work sum and its predictable compensator to the original history clock. Their common small native expectation is proved first. On live-to-live marks, the added receiving birth and the continuous clock pay the two endpoint factors \(G'\) and \(G\) in the mixed-height reoptimization error.

The frozen-height observation reserve and the full true stopping-mark ledger remain separate. No complete signed-current closure is asserted.

## 1. A history clock with a paid expectation

Use the actual early-gray CPB law, with \(g=\alpha A\), the true original box stop, and the decision-uniform convex function \(\Psi_g\) from ETP/GBC. Its full receiving Bregman remainder
\[
 B_\Psi(h,h')=\Psi_g(h')-\Psi_g(h)-\Psi_g'(h)(h'-h)
\]
is nonnegative. GBC/ETP prove
\[
 E\int_0^S\int B_\Psi(H_{t-},H_t(w))
                   q(t,Z_{t-},w)\nu(dw)\,dt\le C\alpha/g.
 \tag{1}
\]
The true stopping receiver is included.

Define the actual optional sum and its predictable compensator
\[
 B_t^{\rm opt}
    =\sum_{0<u\le t\wedge S}B_\Psi(H_{u-},H_u),\qquad
 B_t^{\rm pred}
    =\int_0^{t\wedge S}\int B_\Psi(H_{u-},H_u(w))
                       q(u,Z_{u-},w)\nu(dw)\,du.
 \tag{2}
\]
Positive compensation on finite mark annuli, followed by monotone convergence, gives
\[
 E B_T^{\rm opt}=E B_T^{\rm pred}\le C\alpha/g.
 \tag{3}
\]
Both are genuine increasing processes and are finite almost surely. The optional sum is not replaced by its compensator at a receiving endpoint.

Let \(J^+\) and \(J^-\) be the capped running positive and negative height records:
\[
 J_t^+=\min\{g,\sup_{u\le t\wedge S}(H_u)_+\},\qquad
 J_t^-=\min\{g,\sup_{u\le t\wedge S}(-H_u)_+\}.
\]
FRC gives \(EJ^+\le C\alpha(1+\log A)\), while
\(EJ^-\le EO_*\le C\alpha\). Set
\[
 \boxed{\quad C_t=K_t+J_t^++J_t^-+
                       g(B_t^{\rm opt}+B_t^{\rm pred}).\quad}
 \tag{4}
\]
Then
\[
 E C_T\le C\alpha(1+\log A).
 \tag{5}
\]
The initial records may contribute \(O(\alpha)\); they are not falsely set to zero.

The process \(C\) is adapted, nondecreasing and independent of the observation, horizon and optimizing decision. It has the original \(dK\), an additional continuous increase \(g\,dB^{\rm pred}\), and an actual jump increment at least \(gB_\Psi(H_-,H')\) at each original mark. None of this changes the native row.

Stop honestly when \(C\) first reaches \(\kappa<g\). Before that stop,
\[
 |H|\le C\le\kappa.
 \tag{6}
\]
At a surviving receiver the same bound holds. A true stopping receiver may have \(|H'|>\kappa\) and \(C'>\kappa\); it is retained separately.

## 2. The tapered PCM loss and its lower C-derivative

Use the losses and finite shift family of NMC30, with decisions
\(a\in[\varepsilon,\delta-\varepsilon]\), \(g\le\varepsilon/4\),
\(N\kappa\le\varepsilon/4\), and fixed \(m,q\). Write
\[
 \ell_a(H)=T(H)c_q\delta^{-q}(a_i-H)^q,\qquad
 d_a(H)=\partial_{a_i}\ell_a(H)>0
\]
on the retained band. The augmentation is
\[
 \ell_a^{\rm aug}(H,C)=T(H)c_q\delta^{-q}
          \left[(a_i-H)^q+\int P_q(a_i-H,\zeta C)\pi(d\zeta)\right],
 \quad Z_1=\int\zeta\pi(d\zeta).
\]

The exact NMC estimate is
\[
 \partial_C\ell_a^{\rm aug}(H,C)
          \ge c_q Z_1 d_a(H)
 \tag{7}
\]
whenever \(|H|\le\kappa\), \(C\le\kappa\). Here and below \(c_q>0\) denotes a fixed lower constant, not the normalization \(2^{q-1}\).

The actual minimizers obey
\[
 |a^1-a^0|\le\kappa Z_1.
 \tag{8}
\]
This bracketing proof uses only the sending \(C\le\kappa\), and remains valid for the clock (4).

At a live-to-live mark, \(|H|,|H'|\le\kappa\). For all sufficiently small \(\kappa/g,\kappa/\varepsilon\), the two decision-gradient values are comparable:
\[
 c_{m,q}d_a(H)\le d_a(H')\le C_{m,q}d_a(H).
 \tag{9}
\]
The same holds along the decision segment between \(a^0\) and \(a^1\), since (8) and \(N\kappa\le\varepsilon/4\) keep every own hinge comparable.

## 3. The two genuine endpoint payments

The continuous increase \(g\,dB^{\rm pred}\) in (4) contributes the exact nonnegative term
\[
 G\,\partial_C\ell_a^{\rm aug}(H,C)\,
             g\int B_\Psi(H,H')q\nu(dw)\,dt.
 \tag{10}
\]
On the retained sending population, (7) bounds it below by the sender payment
\(c\,gZ_1Gd_a(H)B_\Psi(H,H')\), integrated over all original marks.

At an actual mark, split the receiving current at the sending clock value:
\[
 G'\ell_a^{\rm aug}(H',C')-G\ell_a^{\rm aug}(H,C)
 =
 [G'\ell_a^{\rm aug}(H',C)-G\ell_a^{\rm aug}(H,C)]
 +G'[\ell_a^{\rm aug}(H',C')-\ell_a^{\rm aug}(H',C)].
 \tag{11}
\]
The last term is nonnegative for every true receiver. If the receiver survives the \(C\)-gate, every intermediate clock between \(C\) and \(C'\) is at most \(\kappa\). Equations (7), (9), and
\(\Delta C\ge gB_\Psi(H,H')\) yield
\[
 G'[\ell_a^{\rm aug}(H',C')-\ell_a^{\rm aug}(H',C)]
       \ge c\,gZ_1G'd_a(H)B_\Psi(H,H').
 \tag{12}
\]

Thus the sum of (10) and (12), restricted to surviving receivers, supplies
\[
 \boxed{\quad
 c\,gZ_1d_a(H)(G+G')B_\Psi(H,H').
 \quad}
 \tag{13}
\]
The predictable and optional terms in (4) are distinct paid increments. Equation (13) does not count one increment twice.

This also does not spend NMC's separate \(\partial_C\ell\,dK\) term, which remains available for its pointwise absorption of negative base-clock reoptimization.

## 4. Exact separation of frozen-height and mixed-height receiving terms

For one fixed decision, the compensated product current can be written
\[
 G'\ell_a(H')-G\ell_a(H)-G\ell_a'(H)(H'-H)
 =\ell_a(H)(G'-G)+X_a,
\]
where
\[
 X_a=G'B_{\ell_a}(H,H')
        +(G'-G)\ell_a'(H)(H'-H).
 \tag{14}
\]

The exact FNH reserve also includes its inverse-power term. Equivalently it is a sum of a frozen-height reserve and the term \(X_a\). The frozen-height reserve is obtained by holding \(H'=H\) in each positive hinge remainder; it can be strictly positive even when \(H\) is constant. This note does not price it by \(K\) or by \(B_\Psi\).

Differentiating the mixed term in the own decision gives the exact identity
\[
 \partial_{a_i}X_a
   =G'B_{d_a}(H,H')+(G'-G)d_a'(H)(H'-H).
 \tag{15}
\]
On \(|H|,|H'|\le\kappa\), the positive function \(d_a\) is convex and decreasing in \(H\), and
\[
 |d_a'(H)|\le C_{m,q}d_a(H)/g,\qquad
 B_{d_a}(H,H')\le C_{m,q}d_a(H)B_\Psi(H,H').
 \tag{16}
\]
To verify the latter inequality, compare second derivatives along the interval between the two heights: \(d_a''\le C d_a(H)/g^2\), while the chosen \(\Psi_g''\) is bounded below by a fixed positive multiple of \(1/g^2\) there. It also gives
\[
 |H'-H|^2/g^2\le C B_\Psi(H,H').
\]

For \(0<\eta\le1\), Young's inequality in (15) therefore yields
\[
 |\partial_{a_i}X_a|
 \le C\eta\,d_a(H)J_G
       +C\eta^{-1}d_a(H)(G+G')B_\Psi(H,H'),
 \qquad
 J_G=\frac{(G'-G)^2}{G+G'}.
 \tag{17}
\]

Integrate (17) along the actual decision segment and use (8)--(9):
\[
 |X_{a^1}-X_{a^0}|
 \le C\eta\,|a^1-a^0|d_{a^1}(H)J_G
       +C\eta^{-1}\kappa Z_1
                  d_{a^1}(H)(G+G')B_\Psi(H,H').
 \tag{18}
\]

Choosing \(\eta=c\sqrt{\kappa/g}\), with a suitable fixed constant, makes the second term in (18) smaller than any prescribed fixed fraction of (13), once \(\kappa/g\) is sufficiently small.

Consequently the genuinely mixed-height curvature part of the negative reoptimization error is absorbed by actual sender and receiver history work. The remaining term is the explicit observational contrast
\[
 C\sqrt{\kappa/g}\,
       |a^1-a^0|d_{a^1}(H)J_G.
 \tag{19}
\]
It has not been silently bounded by a rare-channel moment.

## 5. Exact scope of the unresolved terms

The established absorption applies to live-to-live original marks. It keeps the following obligations visible:

1. The frozen-height FNH reserve must still be compared at the two actual decisions. It is not controlled by (1).
2. The contrast (19) still needs its signed observation/native treatment. Pairing its ratios can help algebraically, but does not by itself permit changing its sending population.
3. Marks that trigger the honest \(C\)-stop have actual \(C'>\kappa\). The lower bound (12) is not asserted there. Their full receiving birth and their actual removal secant must be kept together.
4. If a time-dependent augmentation multiplier is used, its exact derivative and the signed difference of the two true removal currents must be retained. The crude bound on each removal separately can be too expensive.

By (5), the \(C\)-stop probability is at most
\(C\alpha(1+\log A)/\kappa\). The same first moment includes the actual overshoot of the optional jump-work sum, because (3) includes every true receiving mark. This is the correct input for a later signed receiver comparison; it is not a reason to delete that comparison.

One may randomize the threshold independently over \([\kappa,2\kappa]\), replacing the numerical sending gate by \(2\kappa\), if a diffuse population-removal measure is useful. Such a threshold is sampled at birth and is an honest original-law stop. A finite-removal argument must otherwise retain its own actual interpolation decisions.

The original all-parameter target remains unresolved.

## 6. Frozen inputs

- GBC30: `75938f0c5391498ee283f78d9a18ec1b32963c8e`.
- ETP30: `20486e40ead791c69f849ca896fa73d73ca697d1`.
- NMC30: `1d891b6a702d19a8ee362958e56a98bf8cf05385`.
- FRC30: `4c2b5dc7289632d098e57b468e03d6ef31b0066c`.
- FNH30: `dea844896c405a7027642b6d49dd67c5190eb1f7`.
- CPB v2: `9c264371414cff9e6206dfe9c9abb6c36147c00d`.

This source is new and pending independent audit.
