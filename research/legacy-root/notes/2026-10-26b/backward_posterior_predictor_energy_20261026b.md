# Backward posterior predictors and a paid actual velocity reset

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: auxiliary proof, author checked; separate audit requested.
The full kinetic Holder target and the structural spatial-overlap estimate
remain open.

Inputs: the explicit full-baseline SCI construction, phase-Markov
continuation PMI, RV1/RV8, and OPE's canonical positive-time posterior.
The two-time variance decomposition below was proposed by this author;
the bounded-perturbation continuity argument was independently reached
by this author and `/root/alternative_analysis`. No regularity of the
raw forward posterior or a limiting rough law is assumed.

## BPE1. Fixed law, two-time predictor, and exact decomposition

Fix ONE globally extended SCI phase-Markov law with physical cutoff
epsilon>0, velocity kernel

    K_r(z,w)=[lambda+(k_r(z,w)-lambda)1_(|w|>=epsilon)]
                                                        |w|^(-d-sigma),

and transport Y'=V. The initial label I lies in [0,1] and does not affect
the common transition S_(r,u). Write

    eta_r(z)=E[I|Z_r=z],   R(r)=E eta_r(Z_r)^2.

For fixed 0<=s<t, define the terminal observable phi=eta_t and the
backward predictor

    h_r(z)=S_(r,t)phi(z),  s<=r<t;   h_t=phi.             (BPE1.1)

The Markov chain I -> Z_r -> Z_t gives

    R(r)-R(t)=E|eta_r(Z_r)-phi(Z_t)|^2
      =E|eta_r(Z_r)-h_r(Z_r)|^2
          +E Var(phi(Z_t)|Z_r).                        (BPE1.2)

In particular both terms are paid by the actual full-information loss.
For the full causal driving filtration, including I, the process

    M_r=E[phi(Z_t)|F_r]=h_r(Z_r)

is a bounded martingale. Consequently

    E(M_t-M_s)^2=E Var(phi(Z_t)|Z_s)<=R(s)-R(t).         (BPE1.3)

This is a backward harmonic observable on the actual law. It is not an
assertion that the raw forward posterior eta_r solves a backward PDE.

## BPE2. Continuity needed to identify the actual jumps

At fixed epsilon the residual proposal rate mu is finite. Let S_a^0
be the additive kinetic lambda-stable semigroup and let

    B_r psi(z)=int_(|w|>=epsilon)
                [psi(z+(0,w))-psi(z)](k_r(z,w)-lambda)|w|^(-d-sigma)dw.

Then ||B_r||_(infinity->infinity)<=2mu. The explicit interlacing
construction, equivalently its absolutely convergent bounded-operator
Dyson expansion, gives for every bounded Borel terminal phi

    h_r=S_(t-r)^0 phi+int_r^t S_(u-r)^0 B_u h_u du.      (BPE2.1)

All functions are jointly Borel and uniformly bounded. The integral can
be interpreted pointwise by the jointly measurable additive transition
density; no strong measurability in nonseparable L-infinity is needed.

The additive transition density has the form

    S_a^0 psi(z)=int g_a(z'-F_a z)psi(z')dz',
    F_a(y,v)=(y+a v,v).

For a>0, g_a is a probability density, and it varies continuously in
L1 with a and under translation. This follows directly from its kinetic
stable scaling and the continuity of dilation/translation in L1; the
positive density construction is already in OPE2/SCM. It follows that
S_a^0 maps bounded Borel functions to continuous functions, with kernel
L1 continuity jointly in (a,z) on positive a.

To prove joint continuity of h on r<t, split the integral in (BPE2.1)
at u-r=kappa. Its initial portion has magnitude at most 2mu kappa.
On the remainder the kernel L1 continuity and the uniform bound on
B_u h_u permit dominated convergence for nearby (r,z). The small
interval introduced when r changes has the same O(mu kappa) bound.
First pass to the nearby point and then send kappa to zero. The baseline
term is continuous because t-r>0. This proves joint continuity with
constants allowed to depend on epsilon; no derivative estimate is used.

Since Z is cadlag, h_r(Z_r) is cadlag on every compact subinterval of
[s,t). At each phase jump u<t its jump is exactly

    Delta M_u=h_u(Z_(u-)+(0,Delta V_u))-h_u(Z_(u-)).     (BPE2.2)

Equality with the conditional-expectation martingale holds first at
deterministic times and then indistinguishably by cadlag versions. At
the deterministic terminal t there is no phase jump almost surely, and
phi(Z_t) is F_(t-)-measurable. Martingale convergence therefore supplies
the correct terminal value without requiring phi to be continuous.

## BPE3. Full original backward energy is paid

For a bounded square-integrable martingale, the expectation of the sum
of squared jumps on (s,t] is at most its terminal variance increment;
a possible continuous quadratic-variation part is nonnegative. Apply
this fact to (BPE2.2), then compensate the actual velocity jumps:

    int_s^t E int K_r(Z_r,w)
          |h_r(Z_r+(0,w))-h_r(Z_r)|^2 dw dr
      =E sum_(s<u<t)|Delta M_u|^2
      <=E Var(phi(Z_t)|Z_s)
      <=R(s)-R(t).                                    (BPE3.1)

The equality is understood first on physical increment annuli and
then by monotone convergence. The predictable prestate is used in the
compensator; deterministic-time laws have no jump atom, so it may be
written Z_r in the time integral. All integrands are nonnegative.
The continuous representative h on r<t supplies receiving values
directly. This proof does not require differentiating h, an Ito formula
for a rough test function, or a uniform phase density lower bound.

This is the SAME full-baseline SCI kernel and the SAME actual law.
Neither its small jumps nor its residual jumps are dropped. The finite
proposal rate was used only to establish continuity for this fixed law;
the coefficient in (BPE3.1) is one and contains no cutoff dependence.

More precisely, (BPE1.2) and (BPE3.1) together give

    E|eta_s(Z_s)-h_s(Z_s)|^2
       +int_s^t E Gamma_K(h_r)(Z_r)dr <=R(s)-R(t).      (BPE3.2)

The same statements hold from a singular initial law at s=0, since
the backward predictor is already continuous at r=0<t.

## BPE4. Reset velocity once, then use the actual future evolution

Let rho be a probability density supported in B_1, bounded by A, and
rho_a(w)=a^(-d)rho(w/a). At a deterministic r<t, independently draw
W with this density. Starting from Z_r+(0,W), run a fresh copy of the
SAME original SCI transition from r to t; denote its endpoint by Z_t^W.
Keep the original initial label I attached. No coefficient is changed,
and no conditioning on a favorable future event is performed.

Conditioning on the source record and W gives exactly

    E[phi(Z_t^W)|I,Z_r,W]=h_r(Z_r+(0,W)).               (BPE4.1)

The lower stable bound implies

    rho_a(w)<=A a^sigma |w|^(-d-sigma)
                  <=(A/lambda)a^sigma K_r(z,w).

Therefore the source-averaged shift cost satisfies

    E_W,Zr |h_r(Z_r+(0,W))-h_r(Z_r)|^2
                     <=C a^sigma E Gamma_K(h_r)(Z_r). (BPE4.2)

Let L=t-s and D=R(s)-R(t). Integrating and using (BPE3.1),

    int_s^t E|h_r(Z_r+W)-h_r(Z_r)| dr
                                  <=C a^(sigma/2) sqrt(L D). (BPE4.3)

Here and below +W means the velocity increment (0,W). This statement
already compares a velocity reset followed by the full future rough
evolution with the unmodified future predictor; it is not a frozen
coefficient or free-transport replacement.

For a binary immutable label I in {0,1}, the endpoint prediction error
is linear in its terminal prediction:

    |I-phi|=I+(1-2I)phi.

The unmodified error is exactly

    E|I-phi(Z_t)|=2(EI-R(t))=:2D_0.                    (BPE4.4)

Using (BPE4.1), subtracting the unmodified expression and applying
(BPE4.3) yields the actual inserted-path estimate

    int_s^t E|I-phi(Z_t^W)| dr
                      <=2L D_0+C a^(sigma/2)sqrt(L D). (BPE4.5)

The same upper bound controls the integrated squared error because
0<=phi<=1. Equivalently, choose the reset time uniformly on [s,t]; its
mean absolute error is at most 2D_0+C a^(sigma/2)sqrt(D/L).
No receiving-law domination is required. Near-extremality can make
D_0 small through the original predictor bound, but its geometric
exit-probability contribution remains separate from the solution deficit.

One may instead replace the velocity completely by U, independently
uniform on B_R. On source velocities |V_r|<=R_0, its increment density
is bounded by C(R,R_0,d,sigma,lambda)K_r, since |U-V_r|<=R+R_0.
The same argument gives, for the resulting actual endpoint Z_t^U,

    int_s^t E|I-phi(Z_t^U)|dr
      <=2L D_0+C sqrt(L D)+int_s^t P(|V_r|>R_0)dr.    (BPE4.6)

On the source tail the change of a [0,1] prediction is at most one.
This removes source velocity information but retains its original
spatial label. It does not itself estimate subsequent spatial mixing.

## BPE5. Exact surviving term for nonbinary squared comparison

For completeness, define the future conditional variance

    v_r(z)=S_(r,t)(phi^2)(z)-h_r(z)^2>=0.

For a general starting phase predictor eta_r, conditional variance gives

    E|eta_r(Z_r)-phi(Z_t^W)|^2
      =E|eta_r(Z_r)-h_r(Z_r+W)|^2+E v_r(Z_r+W).        (BPE5.1)

The original-law variance E v_r(Z_r) is paid by (BPE1.2). Its shifted
counterpart equals that original value plus

    int v_r(z) d[(P_r U_a)-P_r](z),                  (BPE5.2)

which has no sign or estimate from the original outgoing energy alone.
This identifies the receiving term precisely instead of suppressing it
in a purported channel commutation. For binary-label accuracy, the
linear identity in BPE4 avoids this term entirely. For arbitrary
squared predictor comparisons it remains.

## BPE6. Scope and next mathematical action

The positive results are an actual backward observable whose full
original jump energy is paid by forward information loss, and a
quantitative single velocity reset followed by actual evolution whose
binary-label error is paid by that same loss. Both are independent of
phase-density bounds and avoid a Gaussian-coarse sign assumption.

They do not prove spatial overlap of the two actual populations. In
particular a second reset changes the source law and cannot simply be
charged again to the original time integral in (BPE3.1). Nor does
closeness to ballistic motion imply total-variation overlap. A concrete
next action is to determine whether the family of once-reset actual
endpoint laws has a structural common spatial part, or to build a
controlled iteration with every changed source energy explicitly paid.
That is a new dynamic comparison obligation, not a conclusion asserted
by this note. The full target remains unresolved.
