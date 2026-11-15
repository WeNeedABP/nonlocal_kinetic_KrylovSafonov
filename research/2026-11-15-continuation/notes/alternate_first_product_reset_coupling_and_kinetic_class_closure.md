# A thinned first product reset converts spatial overlap into a uniform phase coupling

Date: 2026-11-15 UTC.
Authors: /root and /root/independent_route.
Abbreviation: **KMC**, version 1.
Status: complete one-attempt coupling lemma; fresh independent audit requested.

Provenance: /root proposed thinning the actual product reset, comparing
ALL selected reset events to the FIRST selected reset, and coupling
their common time/phase component. /root/independent_route reconstructed
the factorial error, conditional path coupling, measurable-kernel and
kinetic-closure details. COR and CFE retain their own provenance. The
local multiscale conversion to a Holder estimate is a separate note
owned by /root, not claimed without that argument here.

## 1. Uniform one-attempt theorem

Use the full original fixed-envelope row CFE1 at its structural
small-contrast threshold. Its global transport is X'=V; the phase
library is finite, its centers are fixed, and all physical marks
are retained. Let P_(s,z) be its actual conservative time-inhomogeneous
Markov law.

Fix a compact phase set K and an attempt duration H=2, in units where
the old-source strip in COR is [1,2]. There is a structural kappa>0
such that, from ANY two initial points z_0,z_1 in K at the same
physical time, the two COMPLETE actual path laws over the attempt
can be coupled so that

    P(Z_r^0=Z_r^1 for all r in [S,H], for some S<=H)
                                                 >=kappa.   (KMC1)

The common time S on this success event lies in [1,2]. The coupling
has exactly the prescribed marginal path laws. Its constants are
uniform in the finite phase/mark complexity and all individual
regularity norms.

The coupling need not be coadapted inside the attempt. No assertion
that either process is a martingale in the full joint filtration is
made. Conditional individual path marginals are sufficient for the
own-exit representation used in the separate multiscale argument.

The same result holds after arbitrary time translation, Galilean
translation and kinetic rescaling. In particular, if

    r=max{|v_1-v_0|, |x_1-x_0|^[1/(1+sigma)]}>0,

there is an attempt of duration 2r^sigma with success probability
at least the SAME kappa for the unit compact set. The common row
is transformed, not replaced by two independently chosen rows.

## 2. A literal product subchannel of the original full row

Put m=d+sigma and choose a normalized Student probability density

    r(v)=c_m <v>^(-m).

For a sufficiently small structural epsilon_0>0 let
g(v)=epsilon_0 r(v). The even receiving channel

    K_even(v,dy)=g(v)[r(y)+r(2v-y)]dy

lies below the original lower jump density. Indeed, writing y=v+w,
the elementary inequality

    |w|<=2 <v><v+w>

gives r(v)r(v+w)<=C |w|^(-d-sigma), and the reflected term has
the same estimate. Choosing epsilon_0 pays both terms inside
lambda nu_sigma(dw). The normalization constant in nu_sigma is
absorbed into this choice.

Mark the PRODUCT half

    J(v,dy)=g(v)r(y)dy                                         (KMC2)

inside the original jumps. This is an actual marking: it does not
subtract a new row or alter the future. Its predictable total rate
is g(V_-), bounded by g_max. It can be realized by independent
thinning of original marks, since the density ratio is at most one.
The reflected half only certifies compatibility with original
increment evenness; it is not silently omitted from the original law.

Now thin these marked product events once more by a fixed independent
probability delta in (0,1]. The selected rate is delta g(V_-),
and the receiver at a selected event has density r(y)dy.

## 3. All reset events have a common time/phase component

For initial point z_i, let A_i^delta be the EXPECTED selected-event
measure on [1,2] times R_x^d times R_v^d:

    A_i^delta(B)=E_i sum_(selected R_l in [1,2])
                       1_B(R_l,X_(R_l),V_(R_l)).

Compensation for the genuine original marking gives

    A_i^delta(dt,dx,dy)
       =delta [E_i g(V_t) 1_(X_t in dx)]dt r(y)dy.             (KMC3)

The jump leaves X unchanged. Pre-jump and post-jump g in the
dt occupation agree outside a countable set of times.

Apply COR to the two deterministic births at time zero and the
initial compact K, with its endpoint ground g. Its uniform weighted
SPATIAL overlap eta_g>0 gives

    |A_0^delta wedge A_1^delta|>=delta eta_g.                 (KMC4)

Here mu wedge nu denotes the common part of two finite measures:
its density with respect to mu+nu is the pointwise minimum of
their two densities. The factor r(y) is the SAME complete probability
receiver, so the overlap is a time/position/velocity overlap at
selected jumps. This is not a statement about ordinary phase
occupation density.

## 4. Thinning controls the loss when only the FIRST event is kept

Let N_H count all selected product events on [0,H], H=2, and let
F_i^delta be the law of the FIRST selected event AFTER time zero,
restricted to that event lying in [1,2]. Thus F_i^delta is a
subprobability on the same time/phase space, and F_i^delta<=A_i^delta.

Since the selected predictable rate is at most delta g_max,

    E_i N_H(N_H-1)
      =2 E_i integral_0^H N_(t-) delta g(V_(t-))dt
      <=delta^2 g_max^2 H^2.                                (KMC5)

The formula is the factorial compensator identity. It needs no
conditional Poisson law or independence of later paths from the
selected events. As (n-1)_+<=n(n-1)/2,

    |A_i^delta-F_i^delta|
                <=(1/2)delta^2 g_max^2 H^2.                 (KMC6)

Events before time one are included in N_H and in the definition
of FIRST. This is important: a later event in [1,2] after an
earlier selected event is part of the paid remainder.

Removing nonnegative submeasures can reduce common mass by at
most their total removed masses. Equations KMC4--6 yield

    |F_0^delta wedge F_1^delta|
       >=delta eta_g-delta^2 g_max^2 H^2.

Choose, for example,

    delta=min{1, eta_g/[2g_max^2 H^2]},
    kappa=delta eta_g/2>0.                                  (KMC7)

Then the common FIRST-event measure has mass at least kappa.
There is no reciprocal event-survival normalization in this estimate.

## 5. Coupling the first-event law and then its actual future

Add one cemetery outcome to each F_i^delta, containing every path
whose first selected event does not lie in [1,2]. The augmented
laws are probabilities. Couple them using the common part
C=F_0^delta wedge F_1^delta on the NONCEMETERY time/phase space.
With probability |C|>=kappa, choose the same triple

    (S,X_S,V_S)

from C/|C|. Complete the residual outcome laws by any coupling.

For a noncemetery outcome, disintegrate the individual actual
marked path law up to its FIRST selected event conditional on
that triple. Sample the two pasts with these conditional laws.
The first selected event is an actual stopping time in each
marginal marked filtration. The strong Markov property therefore
makes its subsequent original path, conditional on the triple,
the genuine continuation P_(S,(X_S,V_S)), with no dependence on
the earlier marked history.

On the common branch use ONE sample of this continuation for
both paths from S through H. On other branches use the appropriate
individual conditional path laws and continuations; on a cemetery
outcome sample the full conditional path law directly. Each complete
marginal is exactly its original marked path law, by disintegration
and the Markov property. Forgetting the auxiliary marks gives the
required original path marginals. On the common branch the phase
states coincide at every later time, proving KMC1.

Nothing in this construction identifies two different kernels.
They use the same time-inhomogeneous transition family after the
matched time/phase point. No assertion of coadaptedness before S
is required or made.

## 6. Measurable dependence on the starting pair and transformations

All spaces involved are standard Borel: phase space, the time/phase
outcome with a cemetery point, and the cadlag marked path space.
The actual finite construction and the global state-Lipschitz
MTS construction supply Borel path-law kernels in initial time,
state, and the transformations used below.

The common part can be chosen measurably in these parameters.
For an explicit version, dominate by F_0+F_1, use a countable
increasing generating family of partitions of the outcome space,
and take the limits of the ratios of cell masses. These conditional
density martingales converge almost everywhere to measurable
Radon--Nikodym versions. Taking their minimum and integrating
produces the measurable common-part kernel. Zero-mass branches
receive any fixed fallback probability.

Regular conditional path laws can likewise be chosen as probability
kernels jointly in the input parameter and the recorded outcome;
the countable-generator construction of conditional probabilities
on standard Borel path space gives such versions. Thus KMC defines
a measurable coupling kernel for a current pair of states, not
merely separate existential couplings that cannot be iterated.

When the coupling is used repeatedly, it is enough to draw its
next complete pair of segments conditional on the joint past at
the start of that attempt. Each INDIVIDUAL segment conditional
marginal is the genuine Markov law from its current point for the
known attempt duration. One must still apply optional stopping
only in an individual marginal filtration; inside-attempt joint
conditioning may reveal future information.

## 7. Exact class closure under time reversal, boosts and scaling

The row has the form

    q(t,x,v,w)=a_0+epsilon Re sum_j a_j(t,w)
                      exp(i[xi_j.x+(zeta_j-t xi_j).v]),
    |a_j(t,w)|<=gamma_j(w), sum_j gamma_j(w)<=1.

All amplitudes and envelopes are even in the physical increment.

For backward classical representation at physical time T, put
u=-v and backward elapsed time r=T-t. The transformed row is

    q_rev(r,x,u,w)=q(T-r,x,-u,-w).

Evenness removes the mark minus sign. Its phase is exactly

    xi_j.x+[(T xi_j-zeta_j)-r xi_j].u.

Thus the new fixed centers are xi_j and T xi_j-zeta_j, the amplitude
is a_j(T-r,w), and the same fixed envelope applies. The backward
position equation becomes X'=u, as required.

For a forward elapsed-time origin t_0, a boost v_c, a position
origin x_c, and scale R>0, write

    t=t_0+R^sigma tau,
    x=x_c+R^sigma tau v_c+R^(1+sigma)y,
    v=v_c+R u,       w=R omega.

The phase becomes a CONSTANT factor, absorbed into the complex
amplitude, times the phase with new centers

    xi_j'=R^(1+sigma)xi_j,
    zeta_j'=R(zeta_j-t_0 xi_j),

namely xi_j'.y+(zeta_j'-tau xi_j').u. The time-dependent v_c
terms cancel exactly. The new envelope is gamma_j(R omega),
whose sum is still at most one; its evenness is unchanged.
The stable time/mark scaling cancels R^sigma against the
R^(-sigma) jump scaling, so a_0 and epsilon are unchanged.

Choose x_c=x_0 and v_c=v_0 at the beginning of an attempt.
The two scaled initial phase points then lie in the fixed
unit compact whenever the displayed kinetic separation is at
most R. Applying KMC1 and reversing the transformation gives
a common endpoint by time 2R^sigma with the same kappa.

## 8. Complete-path moment input for the separate multiscale argument

Original increment evenness and the full stable upper bound give

    P(sup_(u<=T)|V_u-v|>R)<=min{1,C T R^(-sigma)}.

Hence, for every 0<beta<sigma,

    E sup_(u<=T)|V_u-v|^beta<=C_beta T^(beta/sigma).           (KMC8)

This includes all large marks and does not assume a full-tail
first moment. Since KMC has exactly the original marginal path
laws, these complete-path moment estimates hold under the coupling,
regardless of its within-attempt anticipation.

For an attempt of length H R^sigma, let
W_i=R^(-1)sup|V_u^i-v_i|. If the initial kinetic separation is at
most R, the endpoint ratio

    A=max{1, |V_end^1-V_end^0|/R,
              [|X_end^1-X_end^0|/R^(1+sigma)]^[1/(1+sigma)]}

satisfies A<=C_H(1+W_0+W_1). The position estimate is simply
Delta X_end=Delta x+H R^sigma Delta v+
the integral of the two velocity increments. Therefore

    E A^beta<=C_beta,       0<beta<min(sigma,1).              (KMC9)

KMC7 and KMC9 are the exact probability and moment inputs needed
for the proposed multiscale contraction. They do not yet replace
its local exits, source integral, unequal-time comparison, or
Euclidean exponent bookkeeping.

## 9. Proper-class scope

KMC bypasses the native folded selector: it couples the ORIGINAL
CFE row directly. It does not assert that GSM belongs to CFE.
If combined with a complete local multiscale representation, it
can prove a restricted classical Holder theorem for kernels whose
restriction to the target cylinder has this global CFE extension.
The Fourier-envelope and structural small-contrast hypotheses
must remain explicit.

It cannot be applied to arbitrary Borel original rows merely
because they are even and stable-comparable: their spatial
column estimate COR's first input has not been proved. Nor does
KMC imply full-phase occupation density; its common phase law
exists at selected reset jumps, which is compatible with PVO.

## Exact bindings

- COR v1, alternate_spatial_columns_and_actual_reachability_force_colored_overlap.md,
  3d17ea88e389a9af4124d16c2ca9294b9ff7e42a.
- Fresh COR audit, spatial_audit_spatial_columns_actual_reachability_and_colored_overlap.md,
  823abfd7646a8e077cb5c11af0da9d6ff96b3cc2.
- CFE v1, lag_full_mark_fixed_envelope_rows_inherit_small_contrast_spatial_columns.md,
  507aa2ee372ac5c58b9d1588c354b09478fbb8e7;
  extension audit 0cda352b824a9775f9060191e44cad8fd29bcde4.
- AFC v1, e8911003f79a18cefee97b453b59452e7c199a2e.
- MTS v1, 829a206ea3694248868a90b38d7df827371eae99,
  with fresh audit 1437fad6ad13a5a79856cc45a7700f0ec481678e.
- PVO v1, 741a402823f80794aa585c59a676a1a902fc6923.

This note was newly written directly through the authorized GitHub
connector after executor access became unavailable.
