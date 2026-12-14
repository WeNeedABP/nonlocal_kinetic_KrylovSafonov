# The exact posterior-pair decision current and an R-independent gray remainder

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **PGR37**.
Status: proved identities and full-stable gray-remainder estimate;
independent audit requested. The remaining hard-label determinant term
is not controlled here by the actual selected-row history.

## 1. Source, observer and full-current conventions

The complete exact antecedents were read at base commit
`fb881e69d8a65f99c6d090b5c3767608730d6bb9`:

* NFR35, `../../2026-11-22-rigorous-transfer/notes/challenge_near_full_constant_floor_decision_reserve.md`,
  blob `458d6c63c06528355ea2416674d9b95c0b6781ea`, and matching audit
  `dced7109b138086682bf3147b731bcb1a5807614`.
* RTO35, `../../2026-11-22-rigorous-transfer/notes/contact_revealed_capped_observer_actual_history.md`,
  blob `b892602da21bb595d11a16dc13a3cc885e57455c`, and matching audit
  `caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`.
* CFC35, `../../2026-11-22-rigorous-transfer/notes/challenge_capped_future_covariance_superpolynomial_passive_face.md`,
  blob `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`.
* PGC35, `../../2026-11-22-rigorous-transfer/notes/contact_pooled_cap_gray_height_and_all_exponential_sources.md`,
  blob `d51f6af0382a6a33828fdc439d07c9addbe04fd8`, and matching audit
  `80b91d9b118cb35215c0cd1029a93376a3f517d7`.

Fix one actual prior `mu`, of mass one, in phase space `R^n` (`n=2d`),
one positive covariance `Gamma`, and its centered Gaussian `K`. No
density, moment or support condition on `mu` is assumed. The source
features are the actual cap features

    g_i=exp(-B f_i/H), ell=exp(-B),
    ell<=g_i<=1, max(f_0,f_1)=H.

Put `beta_h=B/H` and `D=min(f_0,f_1)`. Let `Lw` be the actual phase
translation of a velocity mark in the chosen common chart. The same
old decision is used at every receiver. Define

    p=K*mu,  a_i=K*(g_i mu),
    theta=(1/2)log(a_1/a_0),   |theta|<=B/2,
    kappa=||Gamma^(-1/2)L||.                               (P1)

Let `r(z,w)=r(z,-w)` be ANY measurable excess coefficient in `[0,Q]`.
In particular it can be the ACTUAL feedback `q-a` constructed once for
RTO's covariance-averaged terminal objective. It is not optimized again
for an individual realized covariance.

After NFR's height-source completion, its remaining linear decision
term on a symmetric finite mark annulus is

    T_r(Gamma)
      =int nu(dw)/2 int b_r(y,w) delta_(Lw)^2 theta(y)dy,

    b_r=e^theta K*(r_w g_0 mu)-e^(-theta)K*(r_w g_1 mu).     (P2)

Indeed the one-sided receiving decision increment has coefficient
`g_0 e^theta-g_1 e^(-theta)`; pairing `w,-w` is legal because `r` is
even and gives exactly P2. This note estimates a declared part of P2.
It does not discard the joint Bregman terms, source/material terms,
or covariance copy from the complete current.

## 2. Exact conditional-Gaussian pair identity

At an output `y` use the common posterior

    pi_y(dz)=K(y-z)mu(dz)/p(y),
    m_i(y)=E_(pi_y) g_i=a_i/p.

For an independent pair `z,z'` sampled from this posterior AT THIS
OUTPUT, write

    Delta_g(z,z')=g_0(z)g_1(z')-g_1(z)g_0(z').

Then

    b_r(y,w)
      =p(y)/(2 sqrt(m_0m_1))
          E_(pi_y tensor pi_y)[(r(z,w)-r(z',w))Delta_g(z,z')]. (P3)

To verify the identity, let `rbar_i=E_pi(r g_i)/m_i`. The left side is
`p sqrt(m_0m_1)(rbar_0-rbar_1)`. The expectation on the right is twice

    m_1 E_pi(r g_0)-m_0 E_pi(r g_1),

by exchanging `z,z'`. This proves P3, with its exact factor two.
For a source-constant coefficient the pair difference is zero, giving
the usual old-decision cancellation without any refitting.

## 3. The cap geometry splits off an exactly gray-small determinant

Choose a measurable label `chi(z) in {0,1}` as follows: `chi=1` when
color zero is active and `chi=0` when color one is active. In the
both-inactive region either choice is legal. With

    t(z)=exp(-beta_h D(z)),  delta(z)=1-t(z),

one has exactly

    g_0=ell+chi(t-ell),
    g_1=ell+(1-chi)(t-ell),

    Delta_g(z,z')=(1-ell^2)(chi(z)-chi(z'))+E_g(z,z'),
    |E_g(z,z')|<=delta(z)+delta(z').                        (P4)

For equal labels, the determinant is plus or minus
`ell(t(z)-t(z'))`. For opposite labels it is plus or minus
`t(z)t(z')-ell^2`, whose difference from `1-ell^2` has magnitude
`delta+delta'-delta delta'<=delta+delta'`. This proves P4 even at
the common plateau, where the features do not depend on the label.

Substitute P4 into P3 and write `b_r=b_hard+b_gray`. The exact retained
hard-label coefficient is

    b_hard(y,w)
      =p(y)(1-ell^2) Cov_(pi_y)(r_w,chi)/sqrt(m_0m_1).       (P5)

This terminology refers ONLY to its determinant. Its denominator and
the decision `theta` in P2 remain the ACTUAL ones, not those of a
new hard-label or passive law.

Since `m_i>=ell`, `|r-r'|<=Q`, and both posterior marginals are `pi_y`,
the other coefficient has the prior-uniform bound

    |b_gray(y,w)|<= (Q/ell) p(y) rho(y),
    rho(y)=E_(pi_y)delta=K*(delta mu)(y)/p(y),
    0<=rho<=1,    int p rho=epsilon:=int delta dmu.          (P6)

The remainder in P6 is small with the ORIGINAL gray feature. Neither
`R` nor a derivative of the original fields appears in its coefficient.

## 4. A shifted posterior Gaussian-moment lemma

Let

    N_y(z)=Gamma^(-1/2)(y-z),
    Q_G(y)=E_(pi_y)|N_y|^2.                                (P7)

All these moments exist at each output, including for a singular prior.
The convolution with a positive Gaussian is smooth and strictly positive.
For `0<c<1/2`, conditional Jensen and Fubini give

    int p(y) exp(c Q_G(y))dy
       <=int mu(dz)int K(y-z)exp(c|N_y(z)|^2)dy
       =(1-2c)^(-n/2).                                    (P8)

The same exponential control holds under a bounded whitened output
shift. For `e in R^n`, put `u=Gamma^(-1/2)e` and

    R_e(y)=p(y-e)/p(y)
          =E_(pi_y) exp(u.N_y-|u|^2/2).

Another conditional Jensen calculation gives

    int p R_e^2 <= exp(|u|^2).                             (P9)

After the change of variable `y'=y+e`, Cauchy--Schwarz and P8 imply,
for `0<c<1/4`,

    int p(y)exp(c Q_G(y+e))dy
       <=exp(|u|^2/2)(1-4c)^(-n/4).                       (P10)

In particular the bound is structural when `|u|<=1`. For any
measurable `0<=rho<=1` of `p`-mass `epsilon`, Jensen under the
probability `rho p/epsilon` now gives

    int p(y)rho(y) Q_G(y+e)dy
       <=C_n epsilon[1+log(1/epsilon)],  |u|<=1.             (P11)

For `epsilon=0` the left side vanishes. No independence between the
gray feature and the posterior noise was used. P10 is what permits
the TRUE receiving output shifts in the next step.

## 5. Gray-weighted paired decision curvature, with every stable mark

Let `pi_(i,y)` be the posterior tilted by `g_i`. Its conditional
second moment of `|N_y|` is at most `ell^(-1)Q_G(y)`. Gaussian
differentiation gives, in the direction `e`,

    D_e^2 log a_i
      =Var_(pi_(i,y))(u.N_y)-|u|^2.

The common `-|u|^2` cancels from `D_e^2 theta`. Hence

    |D_e^2 theta(y)|<=ell^(-1)|u|^2 Q_G(y).                 (P12)

The exact second-difference formula is

    delta_e^2 theta(y)
      =int_(-1)^1(1-|s|)D_e^2 theta(y+s e)ds.               (P13)

For `|u|<=1`, P11--P13 yield

    int p rho |delta_e^2 theta|
       <=C_B |u|^2 epsilon[1+log(1/epsilon)].               (P14)

For arbitrary `e`, boundedness of the OLD decision gives instead

    int p rho |delta_e^2 theta|<=2B epsilon.                (P15)

With `e=Lw`, split the FULL stable mark integral at `|w|=1/kappa`.
Using P14 inside and P15 outside gives

    int nu(dw)/2 int p rho |delta_(Lw)^2 theta|
       <=C_(B,n,d,sigma) kappa^sigma
                             epsilon[1+log(1/epsilon)].     (P16)

The radial calculation is
`int min(kappa^2|w|^2,1)|w|^(-d-sigma)dw=C kappa^sigma`.
There is no unpaired first-order stable term. The limit of increasing
finite annuli is justified by this absolute bound for every
`0<sigma<2`; all far receiving marks are kept.

Combining P6 and P16 proves the main estimate

    |T_gray(Gamma)|
       <=C_(B,n,d,sigma) Q kappa^sigma
                             epsilon[1+log(1/epsilon)].     (P17)

The same argument with `rho=1` also shows absolute integrability of
the bounded-coefficient hard term on each positive covariance, but
does not give a small factor for it.

## 6. The exact RTO average and original history debit

Use one physical row already selected for RTO's full fixed terminal
family, and the independent capped future covariance from that same
construction. The original features and prior are fixed while that
covariance is averaged. Consequently `epsilon=int delta dmu` is
COVARIANCE-INDEPENDENT. CFC supplies on this observer

    E_N kappa_(Gamma_t^T)^sigma<=C/(T-t).                   (P18)

Therefore P17 averages directly, with no posterior-law substitution
or correlation inequality, to

    E_N |T_gray(Gamma_t^T)|
      <=C Q (T-t)^(-1) epsilon(t)[1+log(1/epsilon(t))].      (P19)

The common future height buffer multiplies both source features by
`s(t)<=1`. It leaves `theta` unchanged and multiplies P2, P3 and
P17 by exactly `s(t)`. The ORIGINAL gray `delta=1-exp(-BD/H)` is
still the one in epsilon; using the larger total shifted gray deficit
is unnecessary. RTO's nonnegative multiplier is outside the covariance
expectation, so it preserves the estimate. A preselected finite
terminal combination can then be integrated on its declared positive
age region; no terminal-dependent optimizer is introduced.

On the same actual law PGC gives

    epsilon(t)<=beta_h E D(t)
       <=(B/H)[E D(0)+int_0^t(C(u)+eta)du]=:BM(t)/H.         (P20)

The function `x[1+log(1/x)]` is increasing for `0<x<=1`. At bounded
unscaled `M(t)` and fixed `B`, P19 is thus a genuine

    C (log H)/[H(T-t)]                                     (P21)

upper bound, with constants independent of the gray coefficient `R`.
For a variable or small `M(t)`, the literal P19--P20 should be kept;
no positive lower bound on the birth is required.

This estimate is stronger than bounding the gray determinant error
by the entire unsubtracted Jensen gap. It is still only ONE part of
the complete selected excess current.

## 7. Why BRC cannot yet be applied to P3 as written

The conditional pair measure

    Pi(dz,dz')=int p(y)pi_y(dz)pi_y(dz')dy                   (P22)

has both marginals `mu`. Thus its gray marginal cost is exactly paid
by `2 int delta dmu`. But it is not the independent actual pair law,
and it need not be bounded by a uniform constant times `mu tensor mu`.

For example take `mu=(1-epsilon)delta_0+epsilon delta_z` and a fixed
Gaussian. As the whitened separation tends to infinity, the observed
cluster is identified with error tending to zero. If `u(y)` is the
posterior probability of the rare cluster, then

    Pi({z}x{z})=int p u^2
              =epsilon-int p u(1-u) -> epsilon,

whereas `(mu tensor mu)({z}x{z})=epsilon^2`. For each fixed epsilon
one can choose finite separation making the former at least
`epsilon/2`. The domination factor is then at least `1/(2epsilon)`.
For completeness, `int p u(1-u)` is bounded by the Gaussian-affinity
term `sqrt(epsilon(1-epsilon)) exp(-|Gamma^(-1/2)z|^2/8)`, which
proves the stated limit directly.

This is a precise measure mismatch, not a claim that the posterior
pair is physically impossible at one time. Repeated posterior sampling
does not provide an actual kinetic evolution with the even row bounds
needed by BRC/GTC. A new coupling/dynamic argument or a correction
paid by the remaining decision reserve would be required.

## 8. The unproved hard-label repair bridge

The coefficient P5 equals

    p(1-ell^2) u(y)(1-u(y))
       [E(r_w | chi=1,y)-E(r_w | chi=0,y)]/sqrt(m_0m_1),
    u(y)=E_(pi_y)chi.

It measures a difference of the selected excess jump rates between
opposite labels that remain uncertain under the SAME Gaussian output.
It may be order one even when both original gray heights vanish.
This does not imply that the full optimized completed current is
adverse there: the constant floor is feasible at an exact zero-height
source and the favorable free/current terms must remain.

To close the selected-repair route, one still needs to exploit that
actual source-feasible optimization, its full linear height credit,
or its preceding native history to control the P5 contribution after
the favorable terms and the remaining floor reserve are retained.
P17--P21 already pay the declared determinant remainder at an
acceptable R-independent height scale; they do not promote the
remaining hard-label term to a passive or BRC-controlled current.
