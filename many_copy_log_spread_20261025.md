# A pointwise positive log-spread generator for sufficiently many copies

Date: 2026-10-25. Author: `/root/uniform_switching`, following the precise
logarithmic proposal and all-dimensional observation from `/root`.
Status: complete auxiliary candidate, author checked; whole review requested.
This is a pointwise generator lemma. Local rank-selection fluxes and the
target estimate remain open.

## MLS1. Statement, including arbitrary coupled predictable coefficients

Fix d>=1, 0<sigma<2 and 0<lambda<=Lambda. There are a structural integer
N>=2 and c>0 such that the following holds. For V=(V_1,...,V_N) in
(R^d)^N, set

    Vbar=N^(-1)sum_i V_i,
    U_i=V_i-Vbar,
    R_epsilon=(epsilon^2+sum_i |U_i|^2)^(1/2),
    Phi_epsilon(V)=log R_epsilon,   epsilon>0.

Let the joint jump generator have only single-block jumps,

    L Phi(V)=sum_i PV int_[R^d]
                     [Phi(V+e_i w)-Phi(V)]K_i(w)dw,

where each K_i is even and satisfies the full stable bounds lambda,Lambda.
Its coefficients may depend measurably on the entire current configuration,
time, or predictable past. Then, pointwise in every V and epsilon>0,

    L Phi_epsilon(V)>=c lambda N R_epsilon^(-sigma).  (MLS1.1)

N and c are independent of epsilon and the current configuration. No
conditional independence of the velocities is required. For an actual
joint semimartingale application the hypotheses are zero symmetric drift,
no continuous martingale part, and no simultaneous multi-block jumps.
Independent actual copies supply this joint generator even after one
conditions on their common past or selects a block by current positions.

## MLS2. Exact centered increment and the finite bad-block count

Let a_N=sqrt(1-1/N). A jump w in block i changes the centered vector U
by P e_i w, whose norm is a_N|w|, where P removes the block average.
For w=|w|omega put

    t=a_N|w|/R_epsilon,
    c_i(omega)=U_i dot omega/(a_N R_epsilon).

The centered logarithmic increment is exactly

    Delta_i(w)=Phi(V+e_iw)+Phi(V-e_iw)-2Phi(V)
      =(1/2)log[1+2(1-2c_i(omega)^2)t^2+t^4].       (MLS2.1)

Here |c_i(omega)|<=1. Define c_i,max=|U_i|/(a_N R_epsilon). Then

    sum_i c_i,max^2
       =sum_i|U_i|^2/(a_N^2 R_epsilon^2)
       <=N/(N-1)<=2.                               (MLS2.2)

Consequently fewer than eight blocks have c_i,max^2>1/4; using eight as a
uniform upper bound is convenient. Call all other blocks good. In every
direction of a good block, Delta_i>=0 at every jump radius, and on 1<=t<=2,

    Delta_i>=(1/2)log3.

Write omega_(d-1) for the area of S^(d-1) and set

    g_(d,sigma)=omega_(d-1)(log3)(1-2^(-sigma))/(4sigma)>0.

Evenness writes each generator as one half of its centered integral.
The lower bound on the indicated annulus therefore proves

    L_i Phi_epsilon>=lambda g_(d,sigma)
                                  (a_N/R_epsilon)^sigma       (MLS2.3)

for every good block. Nonnegative increments outside the annulus have
not been discarded with the wrong ellipticity constant.

## MLS3. Every bad block has a uniformly integrable negative logarithmic part

For all |c|<=1,

    1+2(1-2c^2)t^2+t^4 >=(1-t^2)^2.

Thus Delta_i>=log|1-t^2|. In particular

    (Delta_i)^- <=[-log|1-t^2|]_+.

The constant

    b_(d,sigma)=(omega_(d-1)/2) int_0^infinity
                       [-log|1-t^2|]_+ t^(-1-sigma)dt

is finite. Near zero the bracket is O(t^2), which uses sigma<2; near
t=1 its logarithmic singularity is integrable; it vanishes for t>=sqrt2.
The upper ellipticity bound therefore gives, uniformly for every bad block,

    L_i Phi_epsilon>=-Lambda b_(d,sigma)
                                  (a_N/R_epsilon)^sigma.      (MLS3.1)

This is the critical difference from a negative inverse-radius power with
a nonintegrable line singularity. The logarithmic estimate is uniform even
when almost all spread lies in one coordinate block. At epsilon>0 the
integrand itself is smooth; the singular majorant only bounds it from below.

Combining MLS2.3 and MLS3.1 gives the explicit lower bound

    L Phi_epsilon >=[lambda g_(d,sigma)(N-8)
                         -8Lambda b_(d,sigma)](a_N/R_epsilon)^sigma.
                                                               (MLS3.2)

Choose any integer

    N>=16+16 Lambda b_(d,sigma)/(lambda g_(d,sigma)).

Then the bracket is at least lambda g_(d,sigma)N/2, and
a_N>=1/sqrt2 yields MLS1.1, for example with
c=2^(-1-sigma/2)g_(d,sigma). All constants have now been specified.

## MLS4. Retained-jump and spatial-rank scope

If the kernels are retained only for |w|<=J, the same proof gives
MLS1.1 on the region

    R_epsilon<=a_N J/2.

The good annulus then lies within the retained range. Every remaining
good contribution is nonnegative, and restricting a bad block's negative
integral only improves its lower bound. No claim is made here about a
uniform positive generator for larger spreads under truncation.

For d=1, a block selected by current spatial ranks has unchanged membership
at a velocity jump, because positions do not jump. The displayed collision
inequality therefore applies to its currently selected N velocities without
an independent inverse-spread estimate for that selected block. Between
velocity jumps, a fixed block has no kinetic transport derivative in this
velocity-only observable. However changes of spatial rank create additional
face/rearrangement terms. Their sign and cumulative size are not controlled
by MLS. In higher dimensions this collision lemma still holds, but no
one-dimensional rank ordering is asserted.

Logarithmic endpoints also remain material. If all initial velocities agree,
Phi_epsilon starts at log epsilon, so its negative initial value diverges
as epsilon decreases. A uniform occupation bound cannot be inferred merely
by sending epsilon to zero in stopped Dynkin. For rank-selected blocks both
that endpoint and their rearrangement fluxes require a further argument.
The result proved here is exactly the pointwise positive collision lemma,
not a completed entropy estimate or a resolution of the target.
