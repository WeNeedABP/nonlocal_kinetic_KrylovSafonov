# Smooth velocity-transverse hypersurfaces have zero actual occupation

Date: 2026-11-01. Author: `/root/stable_diagnostic`, with independent
preliminary reconstruction by `/root/stable_diagnostic/audit_entropy`.
Status: complete auxiliary candidate; full independent audit requested.
This is an actual-law chronological result in every dimension and
every stable order. It does not handle arbitrary Borel graph fields.

## SHE1. Exact theorem

Let (X,V) be an existing kinetic semimartingale on an open time interval
I, with X'=V, V cadlag, zero canonical velocity drift, and no continuous
velocity martingale. Its predictable jump compensator is K_t(w)dw dt,
with increment-even K and the bounds

    K_t(w)<=Lambda |w|^(-d-sigma),             w!=0,
    K_t(w)>=lambda |w|^(-d-sigma),     0<|w|<R_*,
    0<sigma<2.

Predictable dependence on the entire actual history is permitted.
No Markov selection, initial moment, phase density, or independent
additive component of the physical endpoint is assumed.

Let U be an open subset of I times R^d_x times R^d_v. Put

    k=1 if sigma>=1;
    k any positive integer with k sigma>=1 if sigma<1.

Suppose F:U->R is C^k. Then the actual occupation measure rho satisfies

    rho({(t,x,v) in U:F(t,x,v)=0, |grad_v F(t,x,v)|>0})=0. (SHE1)

The assertion is local: it suffices to prove it on a compact source
patch Q inside U with |grad_v F|>=eta>0 at its level-zero sources,
and with a fixed positive future time margin. Exhaustion yields the
displayed statement. In particular, smooth time-dependent receiving
hyperplanes F(t,x,v)=n(t,x).v-c(t,x), with nonvanishing n, have zero
occupation on EVERY Borel carrier subset of their zero set. No
regularity of that subset is required.

For sigma<1 the finite differentiability threshold k sigma>=1 is
a sufficient condition supplied by this proof, not a sharpness claim.

## SHE2. The actual maximal estimate and localization

DSE3 gives, at every actual bounded stopping time tau,

    P(sup_(0<=u<=delta)|V_(tau+u)-V_tau|>a r | F_tau)
                   <=C_a delta r^(-sigma),            (SHE2)

for any fixed a>0. It follows by the actual large-jump count and
conditional Doob inequality for the small-jump martingale. Evenness
and zero canonical drift remove annular drift corrections. We will
choose a small fixed a depending on the source patch and on eta.

Fix a compact source patch Q inside U and a larger compact patch Q'
whose interior contains Q. Enlarge slightly once more if needed to
bound derivatives and use Taylor segments. On Q' let |v|, |F|,
and the required C^k derivatives be bounded. Choose a common future
margin and small r0,c so that a path starting in Q, making a jump
of size at most 2r0 and subsequently changing its velocity by at
most a r0 over time c r0^sigma, stays inside Q'. This follows from
X'=V and the fixed bounds. All successful intervals below therefore
remain in the region where the deterministic estimates are valid.

## SHE3. For sigma<1, level occupation forces vanishing transport jets

For sigma<1, the actual velocity paths have locally finite variation
and are pure jump. Indeed the expected total absolute size of jumps
below one is finite by the upper stable bound. There are only finitely
many larger jumps on a compact interval. The compensator of the
absolutely integrable small jumps is zero by evenness, so zero
canonical drift leaves no continuous finite-variation component.
Consequently V'(t)=0 for almost every time on almost every path.

Set T=partial_t+v.grad_x and H_j=T^j F, j=0,...,k. For j<=k-1,
the localized composition H_j(t,X_t,V_t) is a function of bounded
variation and is differentiable almost everywhere, with

    d/dt H_j(t,X_t,V_t)=H_(j+1)(t,X_t,V_t)              (SHE3)

at its differentiability points. The chain rule uses X'=V and
V'=0; jumps of the composition do not change this a.e. derivative.

A real bounded-variation function has derivative zero at almost
every point of each of its level sets. More generally, if a
differentiable function vanishes at almost every point of a measurable
set A, then its derivative vanishes at almost every density point
of A. Apply this first to H_0=F on the actual level-zero time set,
and then inductively to H_1,...,H_(k-2), which have already been
shown to vanish almost everywhere on that same set. Thus

    H_1=...=H_(k-1)=0
             at rho-almost every point with F=0 in Q'. (SHE4)

This is an occupation statement about the actual law. It is not an
identity of F on a deterministic neighborhood. Each failed-jet
source indicator is deterministic Borel in (t,X_t,V_(t-)) and hence
predictable. Its dt dP integral is zero by SHE4. Compensation on
each finite annulus therefore shows that almost surely no selected
annular jump can originate from a level-zero source with a failed
jet. Countably many dyadic annuli suffice below.

No jet cancellation is needed when sigma>=1, since then k=1.

## SHE4. A cone jump separates from the surface for a stable time

At a good source z=(t,x,v) in Q with F(z)=0 and |grad_v F(z)|>=eta,
write n(z)=grad_v F(z)/|grad_v F(z)|. At scale r<=r0 select increments
in the predictable cone-annulus

    C_r(z)={w:r<=|w|<2r, n(z).w>=(3/4)|w|}.           (SHE5)

Uniform continuity of grad_v F on the larger compact patch gives,
for sufficiently small r0,

    F(t,x,v+w)>=eta r/2,   w in C_r(z).              (SHE6)

This uses only the uniform o(r) first-order remainder when k=1;
no Hessian is assumed in that case. The cone has a fixed solid
angle, so the actual lower intensity satisfies

    integral_(C_r(z))K_t(w)dw>=c_(d,sigma)lambda r^(-sigma),

uniformly in z and in its predictable orientation.

Consider the frozen postjump free path (t+u,x+u(v+w),v+w).
When sigma<1, ordinary Taylor expansion in u and SHE4 show

    |F(t+u,x+u(v+w),v+w)-F(t,x,v+w)|
                                  <=C(r u+u^k),    0<=u<=1. (SHE7)

To check it, the jth derivative in u at zero is H_j(t,x,v+w).
For 1<=j<=k-1, H_j(t,x,v)=0 and
|H_j(t,x,v+w)-H_j(t,x,v)|<=C|w|. The latter uses C^k regularity,
since j<=k-1. The kth derivative along the path is bounded.
Summing the finite Taylor series gives SHE7. For k=1 and sigma>=1,
the same displayed bound with u^k=u follows directly from the
bounded first derivative, without SHE4.

Let tau be the actual source jump time and its mark w be selected
by SHE5. On the actual future event

    G_(tau,r)={sup_(0<=u<=delta_r)
                     |V_(tau+u)-V_tau|<=a r},
    delta_r=c r^sigma,

the actual path differs from that frozen postjump free path in
velocity by at most a r and in position by at most a r u.
The bounded first derivatives of F therefore add an error at most
C a r(1+u). First choose a small so that this is at most eta r/8
for u<=1. Next choose c small and r0 small. Since k sigma>=1,

    r delta_r+delta_r^k <= eta r/(8C)

holds uniformly for r<=r0; at equality k sigma=1 the small factor
c^k pays the borderline term. Also choose c so that SHE2 makes
P(G_(tau,r)|F_tau)>=1/2. Combining SHE6--7 gives

    F(t,X_t,V_t)>=eta r/4>0,
              tau<=t<=tau+delta_r, on G_(tau,r).      (SHE8)

Thus the SAME actual path stays away from the entire zero surface
for a stable-scale interval after the selected jump. Its left limits
satisfy the same strict bound inside that interval.

## SHE5. Disjoint intervals at all scales force zero source occupation

Choose r_j=r0 2^(-j), j=0,...,N-1. The containing annuli are disjoint.
At each scale count jumps with prestate in Q, F=0,
|grad_vF|>=eta and with mark in C_(r_j)(prestate). Failed-jet sources
have no such jumps by SHE3. Call their intervals successful when
G_(tau,r_j) occurs.

All successful intervals across all N scales are disjoint up to
endpoints. A later selected source has F=0 at its prestate, while
SHE8 makes F strictly positive at every left limit inside an earlier
successful interval. A single jump belongs to only one annulus.
All intervals lie in one deterministic bounded time interval by
the fixed future margin. Their total length is therefore bounded
by that interval's length L.

Conditioning at each actual selected stopping time gives success
probability at least 1/2. Only AFTER this conditioning do we use
compensation on the predictable cone/source count. No future-dependent
success indicator is inserted into a compensator formula. The lower
rate and duration cancel their scale powers, giving

    L >= (c c_(d,sigma)lambda/2) N
          E int 1_Q(t,X_t,V_t)1_(F=0)1_(|grad_vF|>=eta)dt. (SHE9)

Let N increase to infinity. The occupation on the fixed patch
vanishes. Countable compact exhaustion and eta decreasing to zero
prove SHE1.

## Scope and relation to the open target

For sigma<1 the proof uses vanishing transport jets forced by the
pure-jump finite-variation paths, rather than a hinge potential,
whose singularity is unavailable in that range. For sigma>=1 it
uses the same actual excursion packing with ordinary first-order
drift control. Neither argument requires an observed reference
density or a frozen future row.

This excludes a regular velocity-transverse hypersurface on any
carrier subset, unlike SPC's separate-factor carrier restriction.
It does not furnish uniform estimates under arbitrary C^k approximation
of a Borel graph: the usable source patches and scales depend on
the derivatives and velocity normal. An arbitrary jointly Borel
conditional hyperplane field therefore remains outside the result.
The authoritative Holder target is still unresolved.
