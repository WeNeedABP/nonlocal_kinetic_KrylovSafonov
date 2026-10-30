# Independent audit of the Cauchy raw-shell compact-interior estimate

Date: 2026-10-30. Reviewer: /root/binary_current.
Candidate: CRH, trace_cauchy_raw_reciprocal_interior_holder.md,
6625bcf793e63f5a8983f6f703e3dc962cf0ff08.

**Verdict: NO_GAP_FOUND in CRH2--5 at the stated compact-interior scope.**
This is a sigma=1, d=1 proper-class estimate on original boxes bounded
away from the original initial AND final times and from the live-cone
boundary. It is not the full authoritative final-time geometry and
does not settle the unrestricted target.

The whole CRH candidate was read. The exact RCG/RMT inputs were
reconstructed earlier in this window and reread for the associated
raw-path audit:

- RCG, coupling_reciprocal_clock_generator.md,
  eb05e2790378d92ae58269a5194d84d2825a52e3;
- RMT, trace_raw_mark_reciprocal_entropy_threshold.md,
  1b87ba6ae74a1c561ddf2237eab22ac663c9e264;
- SCH, trace_sparse_spectrum_holder_class.md,
  58f34d7791c9500987326f5bbebd7ad78efa8765, with its independent
  classical-interface audit binary_sparse_holder_realization_audit.md,
  d9125a09b74b8338531952ed0978aafaba0ffe2d, and communication audit
  root_sparse_holder_communication_audit.md,
  23c51bcc4a64854e03b41204d5d251620e8c8e66.

SCH's already audited proper-class theorem is inherited here. No
path-law change of measure is used in CRH.

## CRHA1. The swapped equation is exact and its cutoff is legitimate

For s=x, y=t, r=1/v,

    (partial_s+r partial_y)u
          =r(partial_t+v partial_x)f.

The original linearized-principal Cauchy row in CRH1 transforms
exactly to q(z)=a(rz/(r+z)). At sigma=1 the reciprocal Jacobian
factor is one. Thus q is globally between a0-epsilon and
a0+epsilon at every receiving mark, even though it is not ordinary
increment-even. Its correct principal-value drift is included in
this identity; it is not reset to zero.

The original full velocity receiving strip defines bounded u on
the full reciprocal receiving line except the isolated r=0 point,
which can be assigned an arbitrary bounded value. A fixed smooth
cutoff in r, supported strictly inside the larger positive reciprocal
live interval, makes the receiving function globally classical on
the local time-position strip. It agrees with the desired u on the
inner equation cone. There the cutoff introduces no transport
derivative, and altered receivers are a fixed positive distance
away. The globally bounded Cauchy row therefore pays their source
by C||u||infinity.

No regularity of the original far-velocity data or its limit at
infinite velocity is used. The cutoff is only in the classical
receiving function, not in the target coefficient.

The target a has the supplied global SCH representation, with
spatial frequencies +-kappa B^j and arbitrary measurable velocity
frequencies m_j(s). Its per-mark Fourier variation is at most
epsilon. Extending the clocks outside the used new-time interval
is permitted. A local Galilean normalization changes phases and
frequencies within SCH's exact class.

## CRHA2. The raw comparison is an absolutely convergent logarithmic source

At sigma=1, q-a is supported on the exact raw shell mismatch strips.
On sufficiently small marks each strip has Cauchy mass bounded
uniformly by a constant and is located at |z| comparable to M_j^-1.
The strips from distinct sufficiently fine shells are disjoint.
All other marks, including any coarse exceptional shell, can be
put in the separated tail of mass O(delta^-1).

For a receiving function bounded by A and locally velocity
C^gamma with seminorm H, its raw increment on a retained small
strip is bounded by min(2A,H|z|^gamma). The entire comparison
therefore costs

    C A/delta
      +C sum_(M_j>=c/delta) min(A,H M_j^(-gamma)).

Splitting at M=(H/A)^(1/gamma) gives the stated
C_gamma A[1+log(1+H/A)] bound, uniformly in the first shell scale.
If that split lies below the first retained scale, the geometric
tail alone is at most C_gamma A. No number-of-shells factor
depending on kappa remains.

The tail sum also proves absolute convergence of this DIFFERENCE
operator for every positive gamma. In particular its value includes
the full non-even reciprocal drift; no cancellation of a conditionally
convergent first moment is assumed. Neither principal order-one
operator is being asserted to act on an arbitrary C^gamma function:
their classical values in the equation come from the original
classical solution and the exact coordinate calculation.

## CRHA3. The local SCH cylinders fit the transformed receiving domain

Inside nested ordinary transformed boxes with gap delta, choose
kinetic cylinders of radius c delta. At sigma=1 their time/velocity
scales are c delta and their spatial scale is (c delta)^2. Their
velocity centers remain in one fixed compact interval. The
Galilean spatial drift over a cylinder is consequently O(c delta),
which fits the ordinary box margin after choosing c small.

The normalized SCH estimate loses at most delta^(-2gamma) in the
Euclidean gamma seminorm. Its normalized source is multiplied by
c delta; discarding that favorable factor is legitimate for
delta<=1. Since gamma<1, delta^(-2gamma)<=delta^-2.

Every sufficiently close pair fits one such interior cylinder:
for pairs with Euclidean distance O(delta^2), the central velocity
is bounded and the additional Galilean shear is of the same
O(delta^2) pair size. Pairs farther apart are bounded directly
using the supremum A. There is no multiplication by a covering
cardinality in this pairwise seminorm argument.

The full receiving strip of each such cylinder stays in the fixed
transformed time-position domain. The velocity cutoff already
provides all receiving velocities. The ORIGINAL time coordinate
is now the transformed position, so its positive compact margins
are essential here. This is exactly why no uniform assertion at
original t=1 follows from this proof.

The local source bound from CRHA2, using the larger box's seminorm,
now gives

    H(r)<=C delta^-3 [F+A log(1+H(R)/A)].

The exponent delta^-3 is a harmless upper bound on the explicit
delta^-2 local-estimate and delta^-1 separated-tail losses.

## CRHA4. The absorption has no hidden uniform classical assumption

Normalize by F=A+||h||infinity when F>0. Since a log(1+x/a)
increases with a>0 and A/F<=1, the normalized estimate becomes

    H(r)<=C delta^-3 [1+log(1+H(R))].

For eta in (0,1], maximizing log(1+x)-eta x proves
log(1+x)<=eta x+log(1/eta). Choosing eta proportional to
theta delta^3 yields

    H(r)<=theta H(R)+C_theta delta^-4.

With theta=2^-6 and radii whose gaps are proportional to 2^-l,
the error series is bounded by a constant times
sum (16 theta)^l and converges. The remaining term is
theta^m H(r_m)<=theta^m H(2), which tends to zero because this
ONE classical solution has finite H(2). A uniform a priori bound
on that larger classical seminorm is not assumed.

Undoing the normalization gives the uniform inner estimate.
A finite covering and the smooth locally bi-Lipschitz reciprocal
coordinate map transfer it to every stated compact original box.

## CRHA5. Exact scope

Arbitrary measurable clock functions cause no realization or PDE-null
set problem here: CRH applies the established SCH theorem to a
classical equation with a bounded measurable source. Its new work is
the exact coordinate swap, the locally integrable raw comparison,
and the logarithmic absorption. No original actual-law existence
or path equivalence is required.

The result is consistent with RAD's actual reciprocal path-law
singularity. That singularity does not prevent this compact-interior
classical estimate. The argument makes no claim at the original
final-time edge, at sigma>1, or for kernels without the stated
reciprocal sparse shell structure.
