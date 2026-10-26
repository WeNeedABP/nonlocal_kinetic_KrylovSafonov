# A linear-logarithmic payment for the velocity-gate jump cross current

Date: 2026-10-26. Authors: `/root/quantitative_coupling` and
`/root/reset_translation`. Status: complete auxiliary candidate,
self-checked; separate audit pending.

Quantitative_coupling proposed the H1--BMO sharpening and reconstructed
the signed-jump transform proof below. Reset_translation supplied the
independent elementary bracket proof in LGC4. Both improve TPF's paid
cross current; neither estimates its remaining receiving collision flux.

Complete inputs read: TPF `transverse_pair_entropy_freezing_20261026.md`,
frozen `bdefae8006082c64d0df2360a08298eb67d624e7`; TCC frozen
`db7ed3f1089b2f19737af468ee50e220288c6c6e`; and TSU frozen
`3a66307e5cc5bd112211ff340f588a51b1ae3d6c`.

## LGC1. Exact original source and gate data

Use TPF's actual stopped pure-jump original pair, with joint jump measure
mu and predictable compensator nu, including its common jumps and the
retained stop-triggering jump. The source colors satisfy

    z_i(t)-z_i(0)=M_i(t)+D_i(t),  |D_i(t)|<=delta,
    0<=z_i<=1,  0<delta<=1.

The low gap is z_0, the high gap is 1-z_1, and their expected sum is
at most 2delta at every bounded stopping time. In particular, using
only the initial and terminal versions of that bound,

    |M_i(T)|<=2,          E|M_i(T)|<=5delta.              (LGC1.1)

The stopped martingales have M_i(0)=0. Their jumps are exactly Delta z_i.

Let P_t=psi(W_t) be TPF's fixed smooth transverse velocity gate. TSU1
gives, for its predictable joint jump increment p(r,w),

    |p|<=J:=2||psi||_infinity,
    integral p(r,w)^2 nu_r(dw)<=C_psi                 (LGC1.2)

before the retained stop. These use the full original joint compensator,
not a symmetry or independence assumption on the joint jump law.

## LGC2. A signed-jump transform with a uniform exponential tail

Let m_i(r,w) denote the predictable increment of the actual source color
at the same joint jump mark. Define

    n_i(r,w)=sgn(m_i(r,w)p(r,w)) p(r,w),
    N_i(t)=integral_(0,t] integral n_i(r,w)(mu-nu)(dr,dw),

with sign zero set to zero. The actual classical test values specify
m_i from the pre-jump state and mark, so this is a legitimate predictable
marked integrand. Its sign may depend on the mark; no claim is made that
it is a scalar predictable transform of P independent of that mark.
The compensator is continuous in elapsed time, hence Delta N_i=n_i.
By LGC1.2, |n_i|<=J and its predictable square rate is at most C_psi.

Fix theta=1/(1+J). The elementary inequality

    exp(theta n)-1-theta n
                       <=(theta^2 exp(theta J)/2)n^2

and the compensated-jump exponential formula give

    E exp( theta N_i(T))<=C,   E exp(-theta N_i(T))<=C.  (LGC2.1)

For precision, the exponential with its exact jump compensator removed
is a nonnegative local martingale. Its expectation is at most one;
the compensator integral is bounded by the deterministic constant
C_psi T theta^2 exp(theta J)/2. Localization and Fatou justify the same
bound for the full square-integrable compensated integral. Consequently

    P(|N_i(T)|>a)<=C exp(-theta a),  a>=0.              (LGC2.2)

Constants do not depend on the source color, delta or the tube width.

## LGC3. Absolute cross payment and improved entropy freezing

The original source martingale and the new transform are square
integrable. Since they are pure jump,

    [M_i,N_i]_T=sum_(r<=T) |Delta z_i(r) Delta psi(W_r)|.

The martingale product identity therefore gives

    E sum |Delta z_i Delta psi|=E[M_i(T)N_i(T)].         (LGC3.1)

All expectations are finite already by L2 Cauchy--Schwarz. Using layer
cake, LGC1.1 and LGC2.2,

    E|M_i(T)N_i(T)|
      <=integral_0^infinity
           min{5delta, 2C exp(-theta a)} da
      <=C delta log(e/delta).                          (LGC3.2)

Thus the expected ABSOLUTE jump cross variation with the smooth gate
has a linear-logarithmic source-gap bound, stronger here than the
square-root bound obtained from the two unweighted L2 brackets.

In TPF, the exact primitive increment obeys

    |Delta B_G|<=C l (|Delta z_0|+|Delta z_1|)

where its spatial cutoff is nonzero. The bounded clock and spatial
weights can be discarded in the absolute estimate. LGC3.2 therefore
replaces TPF3.1 by C l delta log(e/delta). All other TPF terms already
have that bound or the smaller C l delta bound. Consequently

    |E_l|<=C l delta log(e/delta),                      (LGC3.3)

and the signed endpoint-color freezing error after division by TSU's
record mass comparable to l is C delta log(e/delta), uniformly in l.
The frozen scalar receiving collision flux and marked receiving-fiber
cost delta/m_l are unchanged. No target conclusion is inferred.

## LGC4. Independent elementary bracket verification

Here is a more general route, proposed by reset_translation. Let M,N
be square-integrable pure-jump martingales, N with |Delta N|<=J and

    E([N]_T-[N]_rho | F_rho)<=B^2

for every stopping time rho<=T. Set C_t=[M]_t and
D_t=sqrt(C_t+epsilon), epsilon>0. Pathwise Cauchy--Schwarz and
sum Delta C_t/D_t<=2D_T give

    X:=sum |Delta M Delta N|
      <=sqrt(2D_T) sqrt(sum D_t(Delta N_t)^2).

Since D_t-D_(t-)<=|Delta M_t| and |Delta N_t|<=J,

    sum D_t(Delta N_t)^2
        <=sum D_(t-)(Delta N_t)^2+J X.

The conditional remaining-bracket assumption implies

    E sum D_(t-)(Delta N_t)^2<=B^2 E D_T.

To verify this last step, represent the nonnegative increasing D by
its inverse levels. For each attained level, only jumps strictly after
its first passage contribute to D_(t-); apply the conditional future
bracket bound there. The initial D_0 contribution is included separately.
Tonelli gives the displayed inequality, including jumps of D.

Writing x=E X and d=E D_T, Cauchy--Schwarz in expectation gives

    x^2<=2d(B^2 d+J x),
    x<=[J+sqrt(J^2+2B^2)]d.

Let epsilon decrease to zero. Hence
E sum|Delta M Delta N|<=C(B+J) E sqrt([M]_T).
For the source gap martingale, its full optional gap budget bounds the
expected running gap maximum by C delta log(e/delta), by first passage
and integration of min(1,Cdelta/a). Its finite-variation drift is at
most delta, so the usual L1 BDG inequality bounds E sqrt([M_i]_T) by
the same quantity. Applying the displayed estimate to the martingale
part of psi(W) independently recovers LGC3.2. This second proof uses
the full optional gap budget; LGC2--3 require only its terminal versions
and the deterministic square-rate bound available for this gate.

## LGC5. A near-extremal improvement of the RCC source current

RCC `receiving_cauchy_current_bound_20261026.md`, frozen
`495aca283630da8b5a669c26eb329614779c2e57`, proves for its receiving-
integrated source-velocity test B_epsilon that

    ||B_epsilon||_infinity<=C |Delta| log(e/epsilon),
    Gamma_source(B_epsilon)<=C |Delta|^2 epsilon^(-sigma).

This section additionally assumes that RCC's ACTUAL source solution f
is near one extremum: its corresponding initial and retained terminal
nonnegative gap is at most C delta in expectation, and its integrated
PDE drift is bounded by C delta. This assumption is stronger than RCC's
general bounded energy/source assumptions.

The case Delta=0 is immediate. Otherwise, for 0<epsilon<=1, put
b=|Delta|epsilon^(-sigma/2). At a source jump the
receiving primitive factor in B_epsilon is unchanged, as in RCC3.
The normalized increment p=Delta B_epsilon/b has a bounded square rate
and a bounded jump size, since epsilon^(sigma/2)log(e/epsilon) is bounded
for fixed sigma>0. LGC2--3 applied to this predictable jump integrand
therefore give

    E integral_0^tau |Gamma_K(f,B_epsilon)|dr
      <=E sum_(r<=tau) |Delta f Delta B_epsilon|
      <=C |Delta|epsilon^(-sigma/2) delta log(e/delta).  (LGC5.1)

The first inequality follows from the original jump compensator and
the triangle inequality, with its absolute value outside the mark
integral. The full actual jump measure, including residual events and
the retained exit, is used throughout. Thus for a near-extremal source
the RCC cross term has a linear-logarithmic gap cost in place of its
general square-root energy cost. Its original estimate remains valid
without this extra hypothesis. The full receiving L_K g flux in RCC4
is still retained and is not estimated by LGC5.1.
