# A spatial translation modulus for every stationary kinetic OU law

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete actual-law Besov/compactness theorem; author reconstructed;
independent audit requested. No nonstationary decoder retention is asserted.

## QST1. Statement and exact inputs

Use QSP's actual one-dimensional kinetic OU assumptions:

    dX=(V-kappa X)dt,       dV=-beta Vdt+dM,
    beta,kappa>0,          0<sigma<2,
    lambda<=k_t(w)<=Lambda,     k_t(w)=k_t(-w),

with arbitrary predictable history dependence, no continuous velocity
martingale, zero symmetric-truncation drift of M, and one fixed
one-time phase probability pi at every physical time. No moment,
density, Markov or uniqueness hypothesis is added.

The exact concentration input is QSP3, proved from the frozen
terminal PTC theorem:

    pi{|V-kappa X|<=r}<=C r^vartheta,      0<r<=1,     (QST1.1)

for a fixed structural vartheta in (0,1). Sources:

    cutoff_stationary_ou_spatial_krylov.md,
    016d604d7cc1aef8288c425f35e3f171df9f37d9;

    ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
    b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.

Fix a smooth compactly supported spatial cutoff 0<=chi_R<=1,
equal to one on [-R,R]. Put mu_R=chi_R pi_X and

    K=max(2,1+sigma),
    epsilon_* = vartheta/(vartheta+K)>0.

Then mu_R has an L1 density r_R and

    ||r_R(.+h)-r_R(.)||_L1(R)
                          <=C_R |h|^epsilon_*,        |h|<=1. (QST1.2)

Constants depend only on sigma,lambda,Lambda,beta,kappa and the
fixed cutoff. Consequently these localized spatial marginals form
a precompact set in L1, uniformly over all stationary actual laws
in the stated class.

The Lp gain in QSP is stronger than the Lp gain one could extract
from this particular approximation. QST adds a positive translation
modulus and strong L1 compactness, which QSP's Lp bound alone would
not imply.

## QST2. A reciprocal-speed current approximates the full spatial mass

Choose an even smooth function 0<=chi<=1 such that

    chi(y)=0 for |y|<=1,        chi(y)=1 for |y|>=2.

For 0<r<=1 define

    psi_r(y)=chi(y/r)/y,

using its smooth zero extension near y=0. Thus

    y psi_r(y)=chi(y/r),
    ||psi_r^(j)||_infinity<=C_j r^(-1-j),   j=0,1,2,
    sup_y |y psi_r'(y)|<=C r^(-1).                    (QST2.1)

Let Y=v-kappa x and set

    f_(R,r)(x,v)=chi_R(x)psi_r(Y).

Its stationary spatial current is the nonnegative measure

    J_(R,r)(dx)
        =integral (v-kappa x)f_(R,r)(x,v)pi(dx,dv)
        =chi_R(x)integral chi((v-kappa x)/r)pi(dx,dv). (QST2.2)

It satisfies 0<=J_(R,r)<=mu_R. Moreover, by (QST1.1),

    ||mu_R-J_(R,r)||_TV
                       <=pi{|Y|<=2r}<=C r^vartheta,   r<=1/2. (QST2.3)

This is total variation of measures, not merely weak convergence.

## QST3. The current derivative has a structural finite-variation bound

At fixed r the phase test f_(R,r) is bounded and smooth enough for
the actual generator. Its deterministic OU terms are exactly

    (v-kappa x)partial_x f_(R,r)-beta v partial_v f_(R,r)

       =chi_R'(x)chi(Y/r)
          -chi_R(x)[(beta+kappa)Y+beta kappa x]psi_r'(Y).

Equations (QST2.1) and compact support of chi_R imply the bound

    |the preceding expression|<=C_R(1+r^(-1)+r^(-2)). (QST3.1)

For the jump term use the rescaling
psi_r(y)=r^(-1)psi_1(y/r). Splitting the original even marks at r,
the Hessian estimate on the inner marks and boundedness on the outer
marks give, uniformly in the actual row,

    |L_(k_t) f_(R,r)(x,v)|<=C_R r^(-1-sigma).          (QST3.2)

The shifts are in v at fixed x, so the same centered difference
estimate applies to the translated variable Y. No coefficient
derivative, initial moment, or velocity-tail truncation is used.

Apply the actual generator to f_(R,r)(x,v)phi(x), with phi compact
smooth, and integrate over physical time [0,1]. The stationary
endpoint expectations cancel. The resulting identity is

    integral phi' dJ_(R,r)+integral phi dB_(R,r)=0,
    ||B_(R,r)||_TV<=C_R r^(-K),       K=max(2,1+sigma). (QST3.3)

Here B_(R,r) is the literal time average of the bounded generator
source in (QST3.1)--(QST3.2); the coefficient process itself need
not be stationary. Thus

    partial_x J_(R,r)=B_(R,r)

in distributions. The same mollification argument as QSP4 supplies
a nonnegative compactly supported BV density j_(R,r) with

    J_(R,r)(dx)=j_(R,r)(x)dx,
    ||j_(R,r)||_L1<=1,
    |D_x j_(R,r)|(R)<=C_R r^(-K).                     (QST3.4)

## QST4. Translation estimate and strong compactness

Since the absolutely continuous measures in (QST3.4) converge to
mu_R in total variation by (QST2.3), mu_R is itself absolutely
continuous. Write its density r_R.

For any spatial translation h, the BV translation inequality and
(QST2.3)--(QST3.4) yield

    ||r_R(.+h)-r_R(.)||_1
       <=2||r_R-j_(R,r)||_1
                      +||j_(R,r)(.+h)-j_(R,r)(.)||_1
       <=C_R[r^vartheta+|h|r^(-K)].                  (QST4.1)

For sufficiently small |h| choose
r=|h|^(1/(vartheta+K))<=1/2. The remaining bounded h range is paid
by ||r_R||_1<=1. This proves (QST1.2).

All densities have uniformly bounded L1 norm and support in one
fixed compact interval. Their uniform translation modulus therefore
gives precompactness in L1 by the elementary translation compactness
criterion. It is also the explicit local
B^(epsilon_*)_(1,infinity) bound.

If a family additionally has uniformly tight spatial tails, this
local compactness upgrades to global L1 precompactness by cutoff
exhaustion. Stationary OU laws do have uniform small moments by
their linear stochastic-convolution formulas, but no such global
upgrade is needed for (QST1.2), and none is silently assumed here.

## QST5. Why this still needs actual stationarity

For a nonstationary law the same bounded-test argument controls
the time-INTEGRATED current, with two finite endpoint measures
added to B_(R,r). It can therefore give a translation modulus for
a time-erased occupation. It does not control the current at a
fixed time, because the temporal derivative of its mass remains.

For a stationary phase law, this distinction disappears and QST
is a genuine one-time spatial compactness theorem. To apply it to
the ancient sharp construction, one must still obtain a stationary
OU law while retaining a spatially readable tag or another
nontrivial sharp-field observable. Averaging different microscopic
decoders is not covered by the translation estimate.

Uniform lower-density and overlap claims require their own
stationary communication argument; they are not inferred solely
from upper regularity or L1 compactness in this note.
