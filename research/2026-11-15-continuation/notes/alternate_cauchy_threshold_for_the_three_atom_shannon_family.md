# The three-atom Shannon mechanism changes sign at order one

Date: 2026-11-15 UTC. Author: /root/independent_route.
Abbreviation: **CTS**, version 1.
Status: proved auxiliary asymptotic for the SSN family; general source
monotonicity at order at most one remains open.

SSN proves a negative positive-source derivative for every fixed stable
order 1<sigma<2. Its fixed-parameter three-atom construction does not
extend to sigma<=1. At the Cauchy endpoint this note computes a positive
logarithmic term that dominates the negative satellite. Below order one
a positive far-face term has an even larger power. These are statements
about that precise family, not a proof of universal monotonicity.

## 1. Exact family and derivative

Use the Fourier normalization hat p_t(xi)=exp(-t |xi|^sigma), and

    K(x)=int_1^infinity p_t(x)dt/t.

Fix c>1 and m,kappa,n>0, all independent of L. The colored prior and
positive source are

    mu_0=(kappa/L)delta_(-L)+m delta_0,
    mu_1=n delta_(cL),
    beta=delta_(0,0).

Let D_L denote the source derivative of the Shannon face functional
in SSN3. Write K_s=K(x), K_-=K(x+L), K_+=K(x-cL),
epsilon=kappa/L, P_0=mK_s+epsilon K_-, P_1=nK_+, P=P_0+P_1.
The exact full-line decomposition from SSN6 is

    D_L=R_L+E_L-N_L+O_L,
    R_L=int p(x)phi(P_1/P_0)dx,
    phi(r)=log(1+r)-r/(1+r),
    E_L=epsilon int p(x)K_-(x)P_1(x)/[P_0(x)P(x)]dx,
    N_L=epsilon int K_s(x)p(x+L)P_1(x)/[P_0(x)P(x)]dx,
    O_L=n int K_s(x)p(x-cL)/P(x)dx.                 (CTS1)

All four terms are nonnegative. Uniformly in every stable order under
consideration,

    0<=N_L<=kappa/(mL),                              (CTS2)

because K_s/P_0<=1/m and P_1/P<=1. Source differentiation is legitimate
for each L by P_0>=mK_s, as in SSN4; there is no formal infinite-entropy
subtraction in CTS1.

## 2. Exact Cauchy asymptotic

At sigma=1,

    p(x)=1/[pi(1+x^2)],
    K(x)=atan(|x|)/(pi |x|),
    K(0)=1/pi,
    |x|K(x)->1/2,
    |x|p(x)/K(x)->2/pi.                             (CTS3)

Consequently

    int_(|u|<=R) p(u)/K(u)du=(4/pi)log R+O(1),
                                                        R>=2. (CTS4)

The error is bounded because p(u)/K(u)=2/(pi |u|)+O(|u|^-2).
We prove

    D_L ~ [2/(pi c)] (log L)/L>0.                   (CTS5)

### 2.1. The source and correction terms are lower order

On |x|<=cL/2, P_1/P_0<=C(1+|x|)/L. Since
phi(r)<=r^2/2, the corresponding part of R_L is O(1/L).
On |x-cL|<=cL/2, p(x)<=C/L^2 and

    log(1+P_1/P_0)
      <=log(1+C L/(1+|x-cL|)).

Its integral over that interval is O(L), by the change of variables
u=(x-cL)/L and the integrability of log(1+C/|u|) at zero. It therefore
contributes O(1/L). The remaining region outside the source interval
has both |x| and |x-cL| bounded below by cL/2; the ratio
(1+|x|)/(1+|x-cL|) is uniformly bounded there, and the Cauchy tail mass
is O(1/L). Thus

    R_L=O(1/L).                                      (CTS6)

The source-center ratio also gives

    L E_L<=(kappa/m)int [p(x)/K(x)]K(x+L)dx
      <=C int dx/[(1+|x|)(1+|x+L|)]
      <=C log(2+L)/(1+L).                            (CTS7)

For the last bound split neighborhoods of radius L/2 around 0 and
-L, their bounded intervening remainder if needed, and the two far
tails. Each near integral is at most C log(2+L)/(1+L), while the
far tails integrate (1+|x|)^-2 at cost C/(1+L).
Equations CTS2, CTS6, and CTS7 show that R_L+E_L-N_L is
o((log L)/L).

### 2.2. The opposite face supplies the positive logarithm

Set x=cL+u in O_L, and fix 0<delta<c/2. On |u|<=delta L,

    L K_s(cL+u) lies between
       (1-o(1))/(2(c+delta)) and
       (1+o(1))/(2(c-delta)),

uniformly in that interval. Also

    P(cL+u)/(nK(u))=1+O((1+|u|)/L),                 (CTS8)

where the constant depends on the fixed parameters. Indeed the
source contribution is at most C/L while K(u)>=c_0/(1+|u|), and
the light-satellite contribution is smaller still. Thus this ratio
lies between 1 and 1+C delta+o(1).

Using CTS4, the central integral of L O_L/log L is bounded above
and below by constants which approach 2/(pi c) as delta decreases
to zero. The omitted |u|>delta L part costs at most

    (n/m)int_(|u|>delta L)p(u)du<=C_delta/L,

by P>=mK_s. After multiplication by L/log L it tends to zero.
First letting L tend to infinity, then delta tend to zero, gives

    L O_L/log L -> 2/(pi c).                         (CTS9)

This proves CTS5. All tails have been retained. In the alternative
normalization hat p_t=exp(-ell t |xi|), the same argument gives
coefficient 2ell/(pi c); the positive conclusion is unchanged.

## 3. Below order one

For every fixed 0<sigma<1, the constant stable density has matching
tail bounds p(u) asymp |u|^(-1-sigma), and the critical kernel has
K(u) asymp (1+|u|)^-1. The needed lower stable estimate is SVS13,
proved there by a single large positive subordinator jump. The
critical estimate follows directly from stable scaling and positivity.

In O_L set x=cL+u and restrict, for example, L<=u<=2L. All distances
to the three centers are then comparable to L. Therefore

    K_s(x)>=c_1/L,
    P(x)<=C_1/L,
    p(x-cL)>=c_2 L^(-1-sigma).

Integration over an interval of length L yields

    O_L>=c_3 L^(-sigma).                             (CTS10)

Since all other terms except N_L are nonnegative, CTS2 implies

    D_L>=c_3 L^(-sigma)-kappa/(mL)>0

for all sufficiently large L. This proves eventual positivity for
every fixed subcritical order. It does not quantify an optimal rate
or determine the sign for bounded L.

## 4. A targeted numerical check, with its limits

The Cauchy pure opposite-color center causes CTS9. One possible repair
is to place BOTH colors at that center, which cancels its leading local
posterior discrepancy. The diagnostic
`../code/alternate_cauchy_mixed_cluster_probe.py` tests this geometry:

    x=(-L,0,cL,cL),        colors=(0,0,0,1),
    masses=(a,1,b n,n),    source=(0,0).

It uses the root-owned exact derivative formulas, geometric quadrature
panels around every center, and full transformed infinite tails. A
fixed grid of 1,600 configurations varied L from 10 to 10,000 and
the other geometric and mass parameters over the explicit code grid.
No negative grid value was found. The twelve smallest normalized
values were checked at doubled panel order and by adaptive quadrature;
their signs remained positive. Some adaptive checks reported roundoff
limitations, which is another reason not to interpret the output as a
certification. The geometric-order checks and reported adaptive error
estimates are preserved in
`../results/alternate_cauchy_mixed_cluster_probe.json`.

This finite experiment proves no universal sign. The analytic content
of this note is CTS2--10 for the original SSN family. At sigma<=1,
general positive-source monotonicity of the Shannon face and compensated
Shannon functional remain unresolved here. A new negative construction
would need a different geometry or mass regime; the fixed three-atom
large-L asymptotic used in SSN cannot supply one.

## Exact dependencies and provenance

- SSN: `shannon_compensated_source_is_negative_above_order_one.md`,
  version 1, blob `f4e679dec4d6639b1a59ac38cb424c19f0a45554`.
  The four-term decomposition was jointly derived with root; this
  threshold analysis is a subsequent calculation by this worker.
- SVS: `../../2026-11-14-continuation/notes/exact_stable_velocity_smoothing_and_native_age_derivative.md`,
  blob `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, Sections 1--4,
  including the self-contained lower bound SVS13,
  read directly for this calculation.

Neither an arbitrary prior/source pair nor this functional sign is a
classical kinetic target solution. The actual native low-work chronology
is absent from these calibrations.
