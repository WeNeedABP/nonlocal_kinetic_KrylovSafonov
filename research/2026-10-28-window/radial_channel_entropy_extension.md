# A deterministic radial-channel entropy criterion beyond exact periodicity

Date: 2026-10-28. Author: `/root/entropy_approximation/square_dini_audit`.
Status: new auxiliary analytic extension; independent audit requested.
This proves an actual-law entropy/communication criterion. It does not
assert a class-preserving classical realization for arbitrary varying
channel structures or a new unrestricted Holder theorem.

Inputs: `entropy_approximation_log_periodic_entropy.md` (LPE), whose
new channel argument is reconstructed below; inherited `angular_entropy.md`
AE2 and AE4; ARE/EAD for the same-smoother remainder payment; and RCE
for deterministic conditional-restart communication. The separate
log-periodic actual-law realization is not used in this analytic lemma.

## RCH1. Radial channels and the exact reference representation

Let nu_rad(dr)=dr/r^(1+sigma) on (0,infinity). Suppose a deterministic
standard Borel parameter space S with a sigma-finite measure mu carries
measurable positive radial measures kappa_s such that

    nu_rad(dr)=int_S kappa_s(dr)mu(ds),                 (RCH1.1)
    kappa_s([R,2R])<=C_s R^(-sigma) for every R>0,
    C_tot=int_S C_s mu(ds)<infinity.                    (RCH1.2)

It suffices that the shell bound holds off one mu-null set. A harmless
factor of two absorbs endpoint conventions. The shell estimate implies
int min(1,r^2)kappa_s(dr)<=C_sigma C_s, by summing dyadic shells, so
each nonzero channel is a legitimate radial Levy measure. Parameters
with C_s=0 contribute no measure and may be removed.

Disintegrate the positive measure mu(ds)kappa_s(dr) over its radial
marginal (RCH1.1):

    mu(ds)kappa_s(dr)=pi_r(ds)nu_rad(dr),               (RCH1.3)

where pi_r is a deterministic probability kernel for nu_rad-almost every
r. This is ordinary sigma-finite disintegration; equivalently first
multiply by min(1,r^2) to obtain a finite measure, then cancel that
strictly positive weight.

Let an ACTUAL conservative kinetic law have the original stable bounds,
X'=V, zero symmetric drift and no continuous velocity martingale. Assume
its predictable even multiplier has the representation

    k_t(r theta)=a_t(theta,r)+d(t,r theta)+e_t(r theta),
    a_t(theta,r)=int_S A_t(theta,s)pi_r(ds),             (RCH1.4)

where A is jointly measurable and predictable, uniformly bounded by M,
and even in theta, while d is a bounded deterministic even increment
correction. Only the FULL actual k is required to be elliptic. Assume

    E_e=E int_0^T int |e_t(w)|^2
                       min(1,|w|^sigma)nu(dw)dt<infinity. (RCH1.5)

Then, under the usual initial-moment conventions of ARE/EAD, its ACTUAL
phase occupation has density rho and a positive entropy bound of the
same form as LPE1.3, with constant depending on the stable parameters,
M, the bound for d, C_tot, the horizon and initial moment data. The
reference cost is at most C M^2 C_tot T and the remainder cost is C E_e.
No generator is replaced by its radial-channel reference.

## RCH2. One channel pays one bounded label's posterior variance

Fix a phase prior and ONE bounded label f with range at most 2M. Use
the same triangular smoother S_h as AE4, with p_h=S_h rho and
b_h=S_h(f rho)/p_h. Let R_h=int p_h b_h^2. Its total drop is at most
Delta=4M^2, and its dissipation identity is the inherited AE4 identity.

For one direction theta and channel s define

    N_(theta,s)(p,b)=int kappa_s(dr) int
       min(p(z),p(z+(0,r theta)))|b(z+(0,r theta))-b(z)|^2 dz.

We claim

    int_0^1 N_(theta,s)(p_h,b_h)dh<=C C_s Delta.         (RCH2.1)

For marks r<=h^(1/sigma), randomize the two-edge path through
q in B(r theta/2,r/8), exactly as AE2. The resulting increment density
is bounded by

    C int_(8|q|/5)^(8|q|/3) r^(-d)kappa_s(dr)
                                  <=C C_s |q|^(-d-sigma). (RCH2.2)

The last interval is covered by a fixed number of dyadic shells, and
r is comparable to |q| there. Both edge lengths are at most
5h^(1/sigma)/8. AE4's local vertical density ratio converts their ordinary
p_h weights to minimum weights. The audited scalar shear-path estimate
therefore gives N_short<=C C_s F_(B_h)(p_h,b_h). Its h integral is at
most C C_s Delta by posterior variance dissipation.

For long marks in [2^j h^(1/sigma),2^(j+1)h^(1/sigma)), AE4's
common-observation inequality and overlap with the smoother at
ell_j=4*2^(j sigma)h give a bound C(R_h-R_(ell_j)) for EACH mark.
By (RCH1.2) the channel mass in this shell is at most
C_s 2^(-j sigma)/h. Hence

    N_long<=C C_s sum_(j>=0) 2^(-j sigma)
                              (R_h-R_(4*2^(j sigma)h))/h.

The exact logarithmic telescoping identity bounds the h integral of
the difference quotient by Delta log(4*2^(j sigma)). The resulting
series is summable, proving (RCH2.1). Only a shell mass upper bound
was used, not periodicity or atomicity. All sums and radial integrals
are nonnegative, so Tonelli applies directly.

## RCH3. The actual reference error disintegrates without changing the prior

At a fixed physical time and direction theta set

    b_(theta,s,h)=S_h[A(.,theta,s)rho]/p_h.

By the exact linear representation (RCH1.4), the posterior reference
coefficient at radius r is int b_(theta,s,h)pi_r(ds). The probability
kernel pi_r is independent of the observation point. Jensen therefore
gives, for the vertical displacement (0,r theta),

    |Delta int b_(theta,s,h)pi_r(ds)|^2
                  <=int |Delta b_(theta,s,h)|^2 pi_r(ds).

Multiply by the SAME actual minimum density weight and integrate in
nu_rad, theta and h. Using (RCH1.3) followed by (RCH2.1) bounds the result
by C M^2 int C_s mu(ds). The labels indexed by s need no continuity
or common finite-dimensional factorization. They are independent of
radius within their own deterministic channels, which is exactly the
property used to reuse each posterior variance.

The correction d has zero posterior displacement. The remainder e is
paid by ARE4's original-label second-moment estimate on the SAME triangular
smoother, giving precisely C E_e after integration in h,w,t. The full
actual ellipticity supplies the positive pair-entropy term. The remaining
entropy rectangle and approximate-identity passage are unchanged from
ARE5/LPE5. This proves RCH1's assertion for actual phase occupation.

Predictable history dependence is handled by conditional averaging on
current phase under the actual forward law. The labels can be averaged
using the finite measure C_s mu(ds), and the original uniformly bounded
representatives remain bounded. This does not assert a state-only
predictable compensator for the original path law.

## RCH4. Kinetic scaling and communication

At a physical velocity dilation r_0>0 define the rescaled channels by

    kappa_s'(B)=r_0^sigma kappa_s(r_0 B).

They still disintegrate nu_rad and have exactly the SAME shell constants:
kappa_s'([R,2R])<=C_s R^(-sigma). The phase kernel becomes pi_(r_0 r).
Thus C_tot and all reference bounds are preserved by every kinetic
normalization. Conditioning on any positive-probability past event also
preserves this deterministic channel structure and the bounds on A.

If additionally int |e_t(w)|^2 dmu_c(w)<=B holds pathwise almost
everywhere, the normalized conditional entropy constant is uniform as
in RCE. Tagged phase full support, stable confinement and a kinetic
Lebesgue density cylinder then exclude a nontrivial immutable spatial
label, with exactly RCE's deterministic-restart scope. Removal of LSP's
fixed finite channel is accommodated by d=-J/nu; its radius-dependent
deterministic correction contributes no posterior displacement.

## RCH5. Aperiodic bounded-length tilings of logarithmic radius

Let (s_n)_(n in Z) be any strictly increasing deterministic sequence
tending to minus and plus infinity, and write ell_n=s_(n+1)-s_n.
Assume only 0<ell_n<=P_0<infinity. Define the phase of q in its tile by

    phi(q)=(q-s_n)/ell_n,  s_n<=q<s_(n+1).

Take S=[0,1), mu=dphi, and define the atomic radial channels

    q_n(phi)=s_n+ell_n phi,
    kappa_phi= sum_n ell_n exp(-sigma q_n(phi))
                                             delta_(exp(q_n(phi))).

Changing variables q=s_n+ell_n phi in each tile proves (RCH1.1).
The induced conditional phase kernel is the point mass at phi(log r),
so (RCH1.4) becomes the literal reference

    a_t(theta,r)=A_t(theta,phi(log r)).                 (RCH5.1)

For a shell R<=exp(q_n(phi))<=2R, every contributing tile meets
[log R,log R+log2] and is contained in its enlargement by P_0 on each
side. Tiles are disjoint, so their total lengths obey

    sum_(n:log R<=q_n(phi)<=log R+log2) ell_n
                                               <=log2+2P_0.

Since exp(-sigma q_n)<=R^(-sigma), (RCH1.2) follows uniformly in phi
with C_phi=log2+2P_0. Thus C_tot<=log2+2P_0. There is no positive
lower bound on tile length and no periodicity requirement on their
sequence. The entropy and communication statements above apply to
arbitrary bounded base/direction/phase fields A in (RCH5.1), with the
stated optional square remainder.

Exact log-periodicity is the special case of equal tile lengths. The
tiling need not itself have any translation period. For example choose
strictly increasing lengths ell_n=1+(1/10)n/(1+|n|). For a phase field
which jumps up at phi=0 and down at phi=1/2, the upward jump positions
are precisely s_n. A nonzero logarithmic period would translate this
ordered upward-jump set by a nonzero fixed index shift, forcing the
strictly increasing sequence ell_n to repeat. This is impossible.
This example establishes absence of an exact log period; it does not
by itself establish exclusion from every older factorized coefficient
class or give a counterexample to any regularity statement.

## RCH6. What this does not supply

The channel geometry here is deterministic and shared by all base rows.
Allowing unrelated channel structures for every base would invalidate
the common-label posterior identity in RCH3. If one tries to represent
arbitrary radial labels by one new parameter for every logarithmic
radius, the total shell cost int C_s mu(ds) is infinite; the estimate
does not become a universal theorem by such relabeling.

For a uniform classical Holder theorem over varying channel geometries,
one must additionally prove compactness of the augmented reference/lift
structure under the original-classical inner limit and the outer LSP
limit. This note does not assume that closure. The exact-periodic case
has that separate interface in LPR; arbitrary tiling closure is a new
obligation. The unrestricted target remains unresolved.

## RCH7. A quantitative complexity obstruction for arbitrary radial rows

The following lower bound was suggested by `/root/entropy_approximation`
and is reconstructed here. It shows that the total channel cost cannot
remain uniformly bounded for arbitrary full-amplitude radial activity,
even allowing a completely different representation for each example.

Let x carry a nonatomic probability measure and let R_1(x),...,R_N(x)
be independent centered Rademacher functions. Choose disjoint unit-length
logarithmic intervals I_j=[b_j,b_j+1). On the corresponding radial blocks
define the stable multiplier

    k(x,r)=a_0+epsilon R_j(x),  log r in I_j,             (RCH7.1)

and set it to a_0 elsewhere. Choose a_0 and epsilon so the original
ellipticity bounds hold. The coefficient is even in the increment by
using r=|w|. One may work in d=1; in higher dimension the same argument
applies at almost every fixed direction. No actual-law or PDE conclusion
is asserted from this coefficient example alone.

Suppose it has a channel representation as in (RCH1.4), with |A_x(s)|<=M,
possibly plus ANY bounded deterministic radial correction d(r). Put

    a_j(s)=E_x[R_j(x) A_x(s)].

Since the R_j are orthonormal in L2 of x, Bessel gives pointwise in s

    sum_(j=1)^N |a_j(s)|^2<=E_x|A_x(s)|^2<=M^2.        (RCH7.2)

On block j the deterministic correction and a_0 have zero R_j projection.
The exact representation therefore gives

    epsilon=int a_j(s)pi_r(ds),
    epsilon^2<=int |a_j(s)|^2 pi_r(ds).                 (RCH7.3)

Integrate in logarithmic radius dq=r^sigma nu_rad(dr) on I_j and use
the disintegration (RCH1.3). Its channel weight is uniformly bounded:

    int_(exp(b_j)<=r<exp(b_j+1)) r^sigma kappa_s(dr)
                                                   <=C_sigma C_s. (RCH7.4)

Indeed the radial interval has ratio e, so two dyadic shells suffice,
and r^sigma is comparable to exp(sigma b_j) throughout. Summing the
integrated (RCH7.3) and then using (RCH7.2) yields

    epsilon^2 N
        <=C_sigma int C_s sum_j |a_j(s)|^2 mu(ds)
        <=C_sigma M^2 C_tot.                           (RCH7.5)

Thus exact representation requires C_tot>=c_sigma epsilon^2 N/M^2.
There is no representation of infinitely many such orthogonal unit-log
blocks with both a fixed finite M and finite total channel cost.

The obstruction is stable under approximate representation. Let

    a_hat(x,r)=int A_x(s)pi_r(ds)+d(r),
    E_tot=sum_j int_(I_j) E_x|k(x,exp(q))-a_hat(x,exp(q))|^2 dq.

Projection onto each R_j contracts L2, so the L2 distance on the disjoint
union of these N log intervals between the projected a_hat and the
constant epsilon signals is at most sqrt(E_tot). Their signal norm is
epsilon sqrt(N). The triangle inequality and the same upper estimate
(RCH7.4)--(RCH7.2) therefore imply

    (epsilon sqrt(N)-sqrt(E_tot))_+^2
                                         <=C_sigma M^2 C_tot. (RCH7.6)

In particular E_tot<=epsilon^2 N/4 still forces a linear-in-N lower
bound for C_tot. Shrinking the individual finite weighted increment
measures by moving the blocks to tiny scales does not alter this bound:
it is measured in the critical logarithmic variable and is invariant
under common kinetic dilation.

This explains the exact relation to the unrestricted target. The channel
criterion makes recurring coefficient labels affordable, including some
aperiodic recurrence structures. It cannot uniformly approximate
arbitrarily many independent radial labels with bounded reference
amplitude and bounded entropy cost. A universal proof would need a new
mechanism beyond this finite-total-channel-variance estimate, or a
law-dependent argument showing that actual occupation avoids the
coefficient complexity exhibited by (RCH7.1). Neither is established here.
