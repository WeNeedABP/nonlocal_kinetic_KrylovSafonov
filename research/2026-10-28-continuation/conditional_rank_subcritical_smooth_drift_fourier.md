# Subcritical Fourier smoothing after a smooth velocity-flow change

Date: 2026-10-28. Author: /root/conditional_rank.
Status: auxiliary theorem, independent audit requested.
Range: 0<sigma<1. This complements BDF without claiming an arbitrary
bounded-drift theorem at subcritical order.

## SDF1. Non-even finite-variation kernels have the required maximal estimate

Let E be an actual cadlag pure-jump finite-variation velocity law with
ZERO continuous finite-variation part and predictable jump density

    lambda_0 |z|^(-d-sigma)<=k_y(z)<=Lambda_0 |z|^(-d-sigma),
    0<sigma<1.

Increment evenness is not assumed. For a stopping time tau, a>0 and
h>0, the probability of a jump larger than a/2 in (tau,tau+h] is at
most C Lambda_0 h a^(-sigma). The expected total variation of all
smaller jumps on this interval is at most

    C Lambda_0 h a^(1-sigma).

Markov's inequality therefore gives

    P(sup_(0<=r<=h)|E_(tau+r)-E_tau|>a |F_tau)
                         <=C Lambda_0 h a^(-sigma).          (SDF1.1)

The estimate also holds when E is frozen after its exit jump from a
domain. No first moment of the large jumps is needed: only their
count is used. The small-jump variation is integrable precisely
because sigma<1.

The finite receiver channel, first-selected-jump lower bound, tube
construction and common terminal receiver in NDF3--5 use only this
maximal bound, the stable lower bound, and a consistent Markov family.
Consequently those arguments remain valid for the present NON-even
pure-jump finite-variation class. Their normalized constants remain
uniform at all scales because the zero continuous drift is preserved
under kinetic rescaling.

## SDF2. Time-dependent nondegenerate transports

Let D=B_R(e_*) in R^d and let E be a consistent strong Markov family
as in SDF1 killed at its first exit from D. Let G(y,e) take values in
R^m, 1<=m<=d. On a fixed clock-time interval assume

    |D_eG(y,e)^T theta|>=d0>0 for |theta|=1,
    ||D_eG||<=D1,   ||D_e^2G||<=D2,
    ||D_eG(y,e)-D_eG(y',e)||<=D3 |y-y'|.                 (SDF2.1)

No uniform bound on the additive-in-e part of G is needed. Then the
complex killed terminal-velocity kernel of integral G(y,E_y)dy obeys

    sup_e ||R^xi_(a,b)(e,.)||_TV
       <= C exp[-c(b-a)|xi|^(sigma/(1+sigma))]            (SDF2.2)

for sufficiently large |xi|, uniformly over a,b in that interval.
Constants depend only on the displayed parameters and the stable
bounds. In particular the killed additive law has a smooth density
in R^m at every positive elapsed clock time.

Here is the entire modification of the audited VCF block argument.
Set r=|xi|^(-1/(1+sigma)), theta=xi/|xi| and, at block start (a,e),

    alpha=D_eG(a,e)^T theta/|D_eG(a,e)^T theta|^2.

Use the two VCF center loops e and e+r alpha ell_0(z), with physical
clock y=a+r^sigma z. Their phase difference is pi plus an error bounded
by

    C(D2 r+D3 r^sigma).                                (SDF2.3)

Indeed subtract the common phase G(y,e), expand in e, and compare
D_eG(y,e) with D_eG(a,e). The factor |xi| r r^sigma is one.
The possibly large time variation of G(y,e) itself is a COMMON phase
and cancels. Tube errors and the common reset error use only D1 and
are exactly VCF's errors. Choose the fixed tube/reset parameters
first, then r small enough that (SDF2.3) is below the required margin.

The near-boundary receiver loss uses SDF1.1 and is unchanged, because
the killing ball D is fixed in the E coordinate. Thus every starting
point has a uniform Fourier block contraction. Killed Markov
composition and iteration give (SDF2.2), just as in VCF. This argument
does not introduce or estimate derivatives of the jump coefficient.

## SDF3. Removing a smooth continuous velocity drift

Let V be an actual consistent strong Markov family with even stable
jump kernel k(y,v,w), no continuous martingale part, and continuous
finite-variation drift b(y,V_y)dy. Suppose b has a global deterministic
flow phi_y(e), normalized at one fixed clock origin, such that on the
clock interval under consideration phi_y is a C2 diffeomorphism and

    m |e-e'|<=|phi_y(e)-phi_y(e')|<=M |e-e'|,
    ||D_e^2 phi_y||<=M2,
    ||D_e phi_y-D_e phi_y'||<=M3 |y-y'|,                (SDF3.1)

with the analogous time control needed for the displayed transport
below. A bounded drift with bounded first and second velocity
derivatives on a fixed time interval has such a global flow. Only
the explicit smooth clock drifts used below need this sufficient case.

Put E_y=phi_y^(-1)(V_y). Because sigma<1, the sample path V has finite
variation on compact intervals: the small jumps have finite total
variation, the large jumps are finite in number, and the continuous
part is exactly its drift integral. The ordinary BV chain rule gives
ZERO continuous drift for E, since

    partial_y(phi_y^-1)(V)+D(phi_y^-1)(V)b(y,V)=0.

Its jumps are the exact transformed jumps, with no compensator
correction inserted into this pathwise identity. Its predictable
jump density in z is

    k_E(y,e,z)=k(y,phi_y(e),phi_y(e+z)-phi_y(e))
                                         |det D_e phi_y(e+z)|.   (SDF3.2)

The global biLipschitz bounds and Jacobian bounds in (SDF3.1) make
k_E stable-comparable, with constants depending only on m,M,d and
the original stable bounds. It will generally not be increment-even;
SDF1 is exactly what permits that loss here.

Kill E in a FIXED ball D. In the original coordinate this kills V on
leaving the moving domain phi_y(D). This is deliberate: no assertion
about a fixed physical velocity killing domain is made. If an original
additive transport F(y,V) is given, its transformed transport is

    G(y,e)=F(y,phi_y(e)).                              (SDF3.3)

Whenever this G satisfies SDF2.1, the killed additive law is smooth
by SDF2.2. In particular uniform nondegeneracy of D_vF is preserved
under the flow, with the singular-value constants adjusted by m,M.
The deterministic space-time coordinate change preserves the
consistent Markov property of the already constructed family; it
does not assert existence or uniqueness for a new rough SDE.

## SDF4. The quadratic positive-velocity clock has an explicit scalar version

In QPH's one-dimensional bounded-parameter case, use phase time y=Y
and W=U+a>0. The actual clock law has continuous drift q/W and kernel
kappa(y,w)/W. Fix a compact positive interval [m,M] and choose a smooth
increasing GLOBAL diffeomorphism h:R->R with derivative bounded above
and below, equal to W^2/2 on [m,M]. Such an h is obtained by smoothly
continuing its positive derivative to constants outside a slightly
larger positive interval.

Set

    E=h(W)-q y.

Choose a fixed interval D and a short y horizon so that
h^-1(D+q y) stays strictly inside [m,M] throughout that horizon. While
E stays in D, its continuous drift is h'(W)q/W-q=0, and its jump
kernel is stable-comparable by the same global-diffeomorphism argument
as SDF3.2. The physical arrival-time derivative is

    G(y,E)=1/h^-1(E+q y)=1/sqrt(2(E+q y)).              (SDF4.1)

On the retained compact set this is smooth, has derivative in E
bounded away from zero, and satisfies SDF2.1 uniformly for |q|<=B.
Thus the exact killed arrival-time law has a smooth density also for
0<sigma<1.

The global monotone extension h is essential. The unrestricted map
W->W^2/2 is two-to-one; using it globally would incorrectly allow a
jump to negative W to re-enter the retained E interval. With the
global increasing h, the inverse of D+q y is exactly the intended
positive velocity interval. Every jump outside it, including every
jump to a negative W, is killed and cannot reappear through a second
branch.

## SDF5. What this pays for QPH, and what it does not

For bounded rescaled q and bounded rescaled affine slope a, SDF4
pays the missing subcritical killed Fourier estimate in QPH4. One
must use the fixed E interval for the generic-boundary passage; its
pullback is a smoothly moving positive W interval. The standard
generic-endpoint proof applies to the cadlag path

    E_t=h(V_t+a+q t)-q[X_t+a t+(q/2)t^2].

Its raw versions converge in J1 whenever a_n,q_n converge and the
original (X_n,V_n) do. The clock remains strictly positive on the
retained domain, and original stable tubes give common open support
by prescribing a smooth E(y) path and converting it back to V(t).

For bounded q and |a| tending to infinity, the QPH5 clock drift
b_a(U)=q a/(a+U) is smooth with uniform derivative bounds on any
fixed compact U region for large |a|. Extend it smoothly outside a
larger compact region with uniform bounds, pull it back by its flow,
and kill in a fixed E interval whose moving image stays in that
region. The transport -aU/(a+U) composed with the flow satisfies
SDF2.1 uniformly. Normalize the deterministic flow at clock zero. Its limiting pulled-back
E is then V, since b_a tends
to the constant q and U=V+qt. This pays the Fourier part of the
large-a confined-marginal passage as well.

For clarity, the one-dimensional velocity-independent QPH coefficient is
also source-receiver symmetric, so its Holder regularity already belongs
to the established divergence-form theory. The new auxiliary content
here is the actual Fourier estimate, including NON-even transformed
kernels and arbitrary rough velocity dependence before the smooth-flow
change; a new one-dimensional Holder theorem is not claimed.

This note does NOT by itself extend the nonsymmetric QPH class for sigma<1: under kinetic
blowup q rescales as q r^(sigma-1), and an unbounded rescaled q
subsequence still has to be treated. It establishes the complete
bounded-q Fourier mechanism rather than discarding that alternative.
Nor does it extend BDF to arbitrary bounded measurable subcritical
drifts. Smooth deterministic flow control is an explicit premise.

Supporting proofs: coupling_nondegenerate_vector_clock_fourier.md
(VCF); coupling_nonlocal_doblin_fourier.md (NDF);
quadratic_scalar_phase_exact_holder.md (QPH).
