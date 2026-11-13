# An actual stationary multiscale law obstructs normalized mark-energy telescoping

Date: 2026-11-13 UTC. Author: `/root/current_bound`.
Abbreviation: **SMT**.
Status: written exact construction and method obstruction; independent audit requested.
This is not a counterexample to the target or to GAC8. It tests a specific
proposed extension of the Hao–Zhang coefficient telescope to infinitely
many arbitrary nonlocal mark labels.

## 1. What is tested

The NPD actual-law inequality controls a positive physical power current by
an integrated coefficient defect, with a factor `gamma-1`. For each mark,
a fixed-label de Bruijn identity is available. A tempting attempt to combine
these labels uses the probability measure

    m_r(dw)=(r/J_sigma) min(1, |w|^2/r^(2/sigma)) |w|^(-1-sigma) dw,
    J_sigma=int_R min(1,|u|^2)|u|^(-1-sigma)du
           =2/(2-sigma)+2/sigma.                         (SMT1)

Here `0<sigma<2` is fixed. The integral of m_r is one. This is the usual
scale-normalized finite second-moment/truncated-rate mark weight.

Given an observed coefficient label `a_w^{theta,r}`, consider

    V_r^theta=int m_r(dw) int_T |a_w^{theta,r}(v)|^2 dm(v),         (SMT2)

where m is normalized Haar probability on the circle of length `2 pi`.
The proposed telescope would assert, for fixed `0<theta0<theta1`,

    int_epsilon^R [V_r^theta0-V_r^theta1] dr/r
         <= C V_epsilon^theta0,                         (SMT3)

with C independent of the coefficient row's radial complexity.
The construction below refutes (SMT3), even with a genuine stationary
kinetic process, a fixed positive physical horizon, a product start,
full stable tails and one fixed ellipticity tuple. The physical density
current itself is zero; (SMT3) is an excessively strong positive-energy
replacement, not the signed current required by GAC.

## 2. One smooth annular coefficient with zero forward flux

Fix nonzero nonnegative smooth bumps `b1,b2` with disjoint compact supports
in `(1,2)`. Extend them evenly to negative arguments and put

    c= [int b1(u)(1-cos u)|u|^(-1-sigma)du]
          /[int b2(u)(1-cos u)|u|^(-1-sigma)du] >0.

Divide `b1-c b2` by its supremum absolute value and denote the result by
chi. Thus chi is smooth, even, not zero, supported in `1<|u|<2`,
`|chi|<=1`, and

    int chi(u)(1-cos u)|u|^(-1-sigma)du=0.               (SMT4)

Fix `a0>b>0`, and for each positive integer N let `k_n=4^n` and

    q_N(v,w)=a0+b sum_(n=1)^N chi(k_n w) cos(k_n v).     (SMT5)

The mark supports are disjoint. Hence every row is even in w, smooth
and periodic in v, and

    a0-b <=q_N(v,w)<=a0+b,                              (SMT6)

with one fixed structural tuple independent of N. All tails are retained:
q_N equals a0 outside the finitely many specified annuli, including a
neighborhood of zero for each fixed N.

Consider the full-line velocity generator

    L_N phi(v)=P.V. int [phi(v+w)-phi(v)] q_N(v,w)
                                      |w|^(-1-sigma)dw.

For each finite N this has an actual conservative realization: use the
homogeneous Lévy measure `(a0-b 1_{A_N}(w))nu(dw)`, where A_N is the union
of the annuli, and interlace the nonnegative bounded-rate kernel
`b 1_{A_N}(w)+b sum chi(k_n w)cos(k_n v)`. The latter is nonnegative
because the annuli are disjoint and `|chi|<=1`. Its total rate is finite
for each N. Standard finite-rate interlacing is explicit here and needs
no rough-kernel martingale existence theorem. Equivalently one may build
it by a dominating finite Poisson clock and accept each mark with the
stated phase-dependent probability.

The projected circle generator preserves normalized Haar measure. To see
this, its forward action on the constant density is

    L_N^*1(v)=int [q_N(v-w,w)-q_N(v,w)]nu(dw)
      =b sum_n cos(k_n v)
                 int chi(k_n w)(cos(k_n w)-1)nu(dw)=0.  (SMT7)

The sine term integrates to zero by evenness; substitution `u=k_n w`
then gives zero by (SMT4). All nonconstant terms lie on finite annuli,
so this computation is absolutely integrable. The homogeneous part
annihilates constants. The conservative finite-perturbation semigroup
therefore preserves Haar probability exactly.

## 3. A genuine full-line kinetic process and its product observation

Start `V_0` uniformly on `[0,2 pi)` and use the full-line process just
constructed. Its residue modulo `2 pi` is Haar at every physical time.
Independently start `X_0` uniformly on `[0,2 pi)` and set

    X_s=X_0+int_0^s V_u du.

This is an actual kinetic process on `R^2`; velocity jumps have their full
stable tails. Its paths are càdlàg in velocity and continuous in position,
so the integral exists on every finite physical horizon pathwise without
requiring an expectation of `|V_s|`.

Set `Y_s=X_s-sV_s`. Conditional on the entire velocity history,
`Y_s mod 2 pi` is uniform, because the independent uniform X_0 is merely
translated. It is consequently independent of that history. Therefore

    (Y_s mod 2 pi, V_s mod 2 pi)

has the product Haar distribution for every physical s. This is a bounded
observation of one actual full-line law, not an invented frozen marginal.
The birth is a true product distribution. Any fixed horizon `0<=s<=T`
is allowed with the same constants. No statement about the unprojected
full-phase density is inferred from this projected stationarity.

## 4. Genuine copy and explicit posterior coefficient

Let an independent stable kinetic future copy of duration r and amplitude
theta act on `(Y_s,V_s)`, then reduce both output coordinates modulo
`2 pi`. The velocity characteristic exponent is

    theta c_sigma r |k|^sigma,
    c_sigma=int_R (1-cos u)|u|^(-1-sigma)du>0.

The sheared spatial component may be correlated with the velocity copy;
its value is irrelevant to the following computation because incoming
Y is Haar and independent. On the mark annulus for mode n, the actual
conditional expectation of the frozen incoming coefficient is exactly

    a_w^{theta,r}(y,v)
       =a0+b chi(k_n w) exp(-theta c_sigma r k_n^sigma) cos(k_n v). (SMT8)

It is independent of y. Outside all these annuli it is a0. This follows
by Fourier convolution against the genuine copy: only the frequency
`(0,k_n)` occurs. The observed uncolored product density stays equal
to one with respect to product Haar measure. Thus for every `gamma>1`,
the absolute power energy is exactly one, and the coefficient-power
potential `int P^gamma a_w^2` equals the square potential in (SMT2).

Integrating the square of (SMT8) in Haar velocity gives

    V_r^theta=a0^2+(b^2/2) sum_(n=1)^N
                      W(r k_n^sigma) exp(-2 theta c_sigma r k_n^sigma),
                                                               (SMT9)

where

    W(h)=(h/J_sigma) int_R
              min(1, |u|^2/h^(2/sigma)) chi(u)^2 |u|^(-1-sigma)du.
                                                               (SMT10)

This is a direct change of variables in (SMT1); no asymptotics or
unverified Markov limit enters. W is continuous and strictly positive
on `(0,infinity)`. In particular

    c_*=(b^2/2)int_1^2 W(h)
          [exp(-2 theta0 c_sigma h)-exp(-2 theta1 c_sigma h)] dh/h >0.
                                                               (SMT11)

The constant depends on fixed sigma, b, chi and the two amplitudes,
not on N.

## 5. Linear scale accumulation and exact failure of the telescope

Choose

    epsilon_N=k_N^(-sigma),
    R_*=2 k_1^(-sigma).

For every n, the interval `[k_n^(-sigma),2k_n^(-sigma)]` lies in
`[epsilon_N,R_*]`. Every summand of the difference in (SMT9) is
nonnegative. Tonelli and substitution `h=r k_n^sigma` give

    int_(epsilon_N)^(R_*) [V_r^theta0-V_r^theta1]dr/r
      >=sum_(n=1)^N (b^2/2)int_1^2 W(h)
          [exp(-2theta0 c_sigma h)-exp(-2theta1 c_sigma h)]dh/h
       =c_* N.                                         (SMT12)

The intervals need not be disjoint: each lower bound belongs to a
different nonnegative summand, so no disjointness is being assumed.
On the other hand, (SMT6) and the probability normalization give

    0<=V_(epsilon_N)^theta0 <=(a0+b)^2.                  (SMT13)

Hence (SMT3) fails for any finite C independent of N. Multiplying the
whole comparison by any fixed positive physical time interval gives
the same obstruction, because the incoming projected law is stationary
at every physical time.

## 6. What survives and what must change

Each fixed mark's coefficient potential decreases under copy amplitude,
and each is bounded by a structural constant times the actual power
energy. Neither property yields the proposed telescope after the
mark-label weights change with r. The changing weights move through
N distinct annular labels and pick up a positive contribution at each
one. This is the precise extra scale-selection cost.

The example does not refute a telescope with a fixed finite coefficient
family, a bounded complexity premise, a paid mark-variation term, or a
signed cancellation depending on the full physical generator. It also
does not disprove any occupation estimate: the observed law in the
example is already as regular as possible.

In fact `partial_s E_gamma=0`, whereas the positive coefficient defect
in NPD11 can be nonzero. Thus a successful unrestricted extension must
retain more of the signed physical interaction, aggregate the row before
forming a positive coefficient square, or use a different mechanism.
Merely normalizing the infinite Lévy labels into a probability measure
at each copy scale does not repair the mark diagonal.

There is no two-color sharp family here. The constant classical field
`f=0`, with source zero, is compatible with the full row, but has no
positive coarse bit risk. Accordingly this is neither a target
counterexample nor an actual counterexample to GAC8/LFB22.

## 7. Exact sources and next executable action

- NPD, `nonlocal_power_current_and_markwise_convex_defect.md`,
  first frozen blob `cbd662110034bd91d4b046d6038b16ba055731ea`:
  actual markwise physical-power bound.
- HPR, `research/2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md`,
  blob `21d444640e21f14562faea66169944a3793e6160`: fixed-label rectangle telescope.
- CRP, `research/2026-11-08-endpoint-communication/notes/coefficient_risk_potential_and_mark_diagonal.md`,
  blob `3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5`: previous exact mark-diagonal obligation.

Next action: preserve the original density difference in NPD10 and test
whether a signed, row-aggregated coefficient functional can be bounded
without the scale-selection debit in (SMT12). A new proposal should vanish
on this stationary test rather than charging each annular coefficient
mode separately. No claim that such a functional has been constructed.
