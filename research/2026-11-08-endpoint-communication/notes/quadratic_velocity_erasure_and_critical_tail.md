# Quadratic velocity erasure at the full stable tail exponent

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: QVE.
Status: **proved refinement of BVS; independent audit requested.**
The main gain is a uniform positive-copy information bound with exponent
sigma, and the corresponding signed normalized-current comparison. The
zero-copy spatial decoder of order sqrt(alpha) is already in RTC; it is
not a new regularity conclusion here.

## 1. A binary information estimate without a first moment

Let (X,V,I) have any probability law on a Euclidean phase space times
{0,1}. No density of X is assumed. Let W be independent, with density

    p_H(w)=H^(-d) p_1(w/H),
    p_1(w)=c (1+|w|^2)^(-(d+sigma+2)/2),   0<sigma<2.

For an observation Y write E(Y)=E[E(I|Y)^2]. Set

    C_H=E(X,V+W)-E(X)>=0.                                 (QVE1)

For every measurable center c(X),

    C_H<=C E[min(|V-c(X)|^2/H^2,1)].                      (QVE2)

Here and below C depends only on d,sigma for this kernel. In particular,
QVE2 requires neither an unconditional nor a conditional first moment.

To prove it, disintegrate at a fixed X=x. Write pi_i=P(I=i|X=x), let
mu_i be the conditional velocity law given X=x,I=i, and put
Q_i=p_H*mu_i and Q=pi_0 Q_0+pi_1 Q_1. Values with pi_i=0 make zero
contribution. Otherwise the conditional gain is exactly

    C_H(x)=pi_0^2 pi_1^2 int (Q_1-Q_0)^2/Q.              (QVE3)

Use the Hellinger convention

    Hel^2(a,b)=int (sqrt(a)-sqrt(b))^2.

Since Q>=min(pi_0,pi_1)(Q_0+Q_1),

    C_H(x)<=2 pi_0 pi_1 max(pi_0,pi_1) Hel^2(Q_0,Q_1)
           <=2 pi_0 pi_1 Hel^2(Q_0,Q_1).                 (QVE4)

The first inequality follows from
(Q_1-Q_0)^2/(Q_0+Q_1)<=2(sqrt(Q_1)-sqrt(Q_0))^2.
The square root of p_1 belongs to H^1, so translations satisfy

    Hel^2(p_H(.-a),p_H(.-b))
             <=C min(|a-b|^2/H^2,1).                    (QVE5)

For the quadratic bound, apply the fundamental theorem of calculus
to sqrt(p_H) in L2; its squared gradient norm is C H^(-2).
The other bound is Hel^2<=2 for probability densities.

Joint convexity of squared Hellinger distance, with the product
coupling mu_0(da)mu_1(db), bounds Hel^2(Q_0,Q_1) by the average
of the left side of QVE5. This convexity follows directly from
Cauchy--Schwarz applied to the two mixtures at each output point.
Finally,

    min(|a-b|^2/H^2,1)
      <=2 min(|a-c(x)|^2/H^2,1)
         +2 min(|b-c(x)|^2/H^2,1),

and pi_0 pi_1<=pi_i for both i. Integrating QVE4 over X proves
QVE2. This proof is conditional on the observed X itself, so it also
applies when X and V are correlated by a joint kinetic copy.

## 2. The actual even-row law supplies a critical weak tail

Retain BVS's one actual physical law, with compactly supported initial
phase distribution and a predictable full even row bounded above by
C nu(dw), where nu(dw)=|w|^(-d-sigma)dw. Its physical velocity is the
pure-jump velocity of that law, with the original even compensation
convention. On a fixed finite physical interval [0,T],

    P(sup_(t<=T)|V_t|>u)<=C_T u^(-sigma),   u>=1.        (QVE6)

For completeness, take u larger than a fixed multiple of the initial
velocity support. The expected number of genuine jumps larger than
u/2 is at most C T u^(-sigma). The remaining compensated jump
martingale has predictable second moment at most

    C T int_(|w|<=u/2)|w|^2 nu(dw)<=C T u^(2-sigma).

Its compensation has zero vector drift by evenness, first on finite
annuli and then in the small-jump L2 limit. On the event with no large
jump, Doob's L2 maximal inequality bounds the probability of velocity
excursion larger than a fixed multiple of u by C T u^(-sigma).
Adjusting constants covers all u>=1. This argument needs no spatial
regularity, Markov uniqueness, or first absolute velocity moment.

The reflected kinetic copy has a stable velocity marginal. The same
estimate and a union bound therefore imply, uniformly in the physical
time and in every copy horizon 0<=tau<=H_c,

    P(|V_obs|>u)<=C_(T,H_c) u^(-sigma),   u>=1.           (QVE7)

Correlation of its spatial and velocity components is retained. The
argument also applies to any of the complete source laws in the fixed
structural interval, using their own actual full even row. It does not
replace their law by an additive physical process.

For H>=1, the layer-cake formula gives

    E[min(|V_obs|^2/H^2,1)]
       =(2/H^2) int_0^H u P(|V_obs|>u)du
       <=C H^(-sigma).                                 (QVE8)

The integral from 1 to H is finite at its upper endpoint because
sigma<2. This is the reason one retains the full exponent sigma,
including when sigma>=1. Applying QVE2 with c=0 gives

    0<=C_H=r_X-r_H<=C H^(-sigma).                       (QVE9)

This is uniform at all positive copy floors and holds at zero copy as
a disintegrated measure statement. It strengthens BVS6; it is not a
total-variation estimate and does not assert an H^(-sigma) analogue
of BVS5 in colored total variation.

## 3. Exact signed-current comparison with all faces retained

Keep BVS's definitions of the actual currents, its fixed-H observation,
and its justified removal of spatial cutoffs at positive copy floor.
In particular T_q^H is the FULL smoothed actual residual current, and
W_X is the ORIGINAL copied spatial information current. BVS7--11 give

    |T_q^H|<=C H^(-sigma),
    D C_H=T_q^H+W_H-W_X,       D=partial_t-partial_tau,
    L_H=log[(r_X+eta)/(r_H+eta)],
    W_H/(r_H+eta)=W_X/(r_X+eta)
                         -T_q^H/(r_H+eta)+D L_H.        (QVE10)

By QVE9, 0<=L_H<=C eta^(-1)H^(-sigma). Thus for a bounded smooth
weight w with Dw=0 on the same fixed rectangle as BVS9,

    |int w(W_H-W_X)|<=C_w H^(-sigma),
    |int w[W_H/(r_H+eta)-W_X/(r_X+eta)]|
                             <=C_w eta^(-1)H^(-sigma).  (QVE11)

The D derivative in QVE10 is integrated over ALL FOUR faces. For a
diagonal strip the real fine and coarse physical-time strips are used;
the two fixed-total-time sides have zero D flux. The constant includes
the fixed face lengths and area. No bound on either absolute current,
its positive part, or the integral of its absolute value follows.

## 4. Uniform native scales

Use the native direct full clipped-curvature budget of STP19 on the
chosen actual complete row. On a fixed physical strip it gives

    int r_H(t,0)dt<=C alpha(1+H^sigma).                  (QVE12)

Combining QVE9 and QVE12 gives

    int r_X(t,0)dt<=C[alpha(1+H^sigma)+H^(-sigma)].       (QVE13)

The choice

    H_alpha^sigma=alpha^(-1/2),
    eta_alpha=alpha^theta,       0<theta<1/2,             (QVE14)

makes both the normalized fine-smoothing cost and the signed
normalized-current comparison error at most

    C alpha^(1/2-theta).                                (QVE15)

Each H_alpha and actual source law is fixed before the copy floor is
sent to zero. The fine floor is then chosen separately for that alpha
by STP's moving-strip approximate-identity argument. No uniform
modulus of the raw native field is asserted. If an SCS law is used,
its R=H/B relation and direct complete-row native margin are retained;
the structural constants in QVE6--15 are uniform over those rows.

The zero-copy consequence int r_X<=C sqrt(alpha) was ALREADY proved
for the ordinary raw TSC law in RTC16 by a capped receiver decoder,
using C[R^sigma alpha+R^(-sigma)] and optimizing R. OLU established
the earlier original-law spatial readability result. QVE's distinct
contribution is the uniform positive-copy quadratic erasure and the
H^(-sigma) signed-current comparison without a sub-sigma exponent
loss. It improves BVS13 to every theta<1/2.

STP's forced logarithmic transport pressure therefore returns to
W_X/(r_X+eta_alpha) with a vanishing error. This is still a lower
pressure statement. A native signed UPPER bound for that same spatial
current is the remaining obligation; QVE does not provide one.

Frozen inputs: BVS `c77a8da6001003fd21ad3bdf1e1a70b9a60273e4`;
STP `4e9be74162b202664b30ab3cc0cda9405ffb64a2`;
OLU `dff516979027fa63cb85d0d789f7e5fd17514f06`.
RTC is `notes/raw_tsc_cohort_decoder_and_copy_current_gate.md`, section 4.
