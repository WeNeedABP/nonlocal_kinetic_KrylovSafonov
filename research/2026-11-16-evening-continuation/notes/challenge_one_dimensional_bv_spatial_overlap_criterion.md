# One-dimensional BV spatial columns suffice for same-time overlap

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **BVO**, version 2.
Status: written conditional overlap theorem; author checked; independent
audit requested. The spatial BV premise below remains additional.

The inherited COR argument uses mixed-time spatial Hölder density
bounds. In one space dimension it is enough to have mixed-time total
variation of the densities. The proof uses the one-dimensional coarea
structure of BV superlevel sets, together with the improved AJS lower
ball mass. This is an alternative regularity premise that permits
discontinuous densities, not a new proof that arbitrary target rows
satisfy it. BV and C^alpha for alpha<1 are generally incomparable;
no nesting of those two function classes is asserted.

## BVO1. A deterministic overlap lemma

Let `I=(-R,R)`, `R>0`, and let two nonnegative densities `rho_i` satisfy

    integral_I rho_i <= M,
    Var_I(rho_i)<=L,                                    (BVO1)

and the common lower ball bound

    integral_(y-r,y+r) rho_i(x)dx >= kappa(r),             (BVO2)

for centers `y in I`, radii `0<r<=R`, and balls contained in I when
needed. In addition assume

    integral_I rho_i >=m>0.                              (BVO3)

Only the bound for i=1 on small interior balls is needed in the proof;
the symmetric version matches the actual-law application. Define

    B=M/(2R)+L,
    a=m/(8R),
    N=2+L/a,
    ell=m/(2 B N),
    r_*=ell/4.                                          (BVO4)

Then B>0, `a<=B`, `0<r_*<R`, and

    integral_I min(rho_0,rho_1)dx
             >= (a/B) kappa(r_*).                       (BVO5)

The densities need not be continuous and may have jumps. All statements
are invariant under modification on Lebesgue-null sets.

## BVO2. Proof by coarea and one interval component

A BV representative satisfies

    esssup_I rho_i <= M/(2R)+Var_I(rho_i)<=B.             (BVO6)

For example, choose a Lebesgue point with value at most its average
plus an arbitrary epsilon; total variation controls the difference
to every other Lebesgue point, then let epsilon decrease to zero.

For each `theta in [a,2a]`, the density mass on `{rho_0<=theta}` is
at most `2R*2a=m/2`. Thus

    |{rho_0>theta} intersect I| >=m/(2B).                 (BVO7)

The one-dimensional coarea identity for a nonnegative BV function is

    integral_0^infinity Per({rho_0>theta};I)dtheta
          =Var_I(rho_0).

It follows that a level `theta in [a,2a]` can be chosen with finite
relative perimeter at most `L/a`. A finite-perimeter set in a bounded
interval agrees a.e. with a finite union of disjoint intervals; every
component contributes two interior endpoints, except for at most two
components touching the interval boundary. Its number of components
is therefore at most `1+Per/2`, and certainly at most N in BVO4.
Combined with BVO7, one component has length at least ell.

Inside that component choose a ball of radius r_* centered in I.
On this ball `rho_0>=theta>=a` almost everywhere, while `rho_1<=B`
almost everywhere. Hence pointwise almost everywhere there,

    min(rho_0,rho_1)>=(a/B)rho_1.

Integrating and using BVO2 proves BVO5. No density-point radius has
been chosen in terms of an individual function. The interval radius
is bounded below by the fixed quantities in BVO4.

For completeness, the coarea input in this one-dimensional use can
also be seen by polygonal approximation of a BV representative: each
crossing of a level counts one boundary point, and integrating the
number of crossings over levels equals the total variation. The BV
limit preserves the corresponding coarea identity and a.e. finite
perimeter levels. This is the standard one-dimensional BV coarea
theorem; no higher-dimensional interior-ball property is used.

## BVO3. Mixed-time statement

Let J be a finite time interval of positive length. Suppose measures
`nu_i(dt,dx)=rho_i(t,x)dt dx` have, for almost every t,

    m<=integral_I rho_i(t,x)dx<=M,

and the same BVO2 lower ball bound at that t. Assume the additional
mixed-time BV estimate

    integral_J [Var_I(rho_0(t))+Var_I(rho_1(t))]dt
                                                  <=C_BV. (BVO8)

Take `L=1+2 C_BV/|J|`. Outside a set of times of measure at most
`|J|/2`, both individual variations are at most L. Apply BVO5 at
every such time with the same B,a,N,ell,r_*, obtaining

    integral_J integral_I min(rho_0,rho_1)dx dt
        >= (|J|/2)(a/B)kappa(r_*) >0.                    (BVO9)

No measurable choice of the selected level or component is needed:
BVO5 gives the same numerical lower bound at each good time.

If `kappa(r)>=c0 r^Q` for `0<r<=R`, all fixed parameters except L
being retained, BVO4 gives

    B<=C(1+L),       N<=C(1+L),
    r_*>=c(1+L)^(-2),       a/B>=c(1+L)^(-1).

Thus a useful explicit consequence is

    integral_J integral_I min(rho_0,rho_1)dx dt
            >= c (1+C_BV)^(-(1+2Q)).                   (BVO10)

The constants may depend on R,m,M,c0,Q and |J|. This records the
quantitative price of the BV bound, rather than only qualitative
compactness.

## BVO4. Actual kinetic law application and endpoint grounds

Consider two positive birth measures supported in one fixed compact
phase set and an old bounded source-time interval, each with total mass
between fixed positive m_* and M_*. Continue each by the same original
full kinetic row, or even by two existing predictable laws with the
same stable bounds, retaining all original jumps. Let J be a later
time strip on which every birth age is bounded above and away from
zero. Let `g(v)` be bounded, nonnegative, and bounded below on every
finite velocity compact. Form the actual weighted spatial measures

    nu_i(dt,dx)=dt integral g(v) mu_i(t,dx,dv).             (BVO11)

The extra hypothesis is that these **actual** measures have densities
with BVO8 on some fixed interval I. Their masses are at most
`M=M_*||g||_infinity`. AJS3, applied to each actual birth and integrated
over the compact birth measures, provides a positive uniform compact
mass m and the same lower ball function kappa for both colors. Here
choose R small enough that AJS applies to all balls used; enlarge the
fixed target compact to contain their centers.

For an endpoint weight `g(v)>=c_g <v>^(-m_g)`, AJS4 gives the exponent

    Q=1+sigma+sigma*m_g/(1+sigma).                       (BVO12)

In particular the native Student order `m_g=1+sigma` has
`Q=1+2sigma`, so BVO10 costs at most the power `3+4sigma` of the
mixed-time BV bound. Unweighted observations use Q=1+sigma and
the power `3+2sigma`.

Combining BVO9 with the scalar inequality

    a theta^2+b(1-theta)^2 >= (1/2)min(a,b)

shows that every measurable common spatial decoder `theta(t,x) in [0,1]`
satisfies

    integral theta^2 dnu_0
      +integral (1-theta)^2 dnu_1 >=c_BVO>0.              (BVO13)

The physical time variable is retained. BVO13 is exactly the type of
weighted spatial overlap used in COR5 and in the first-product-reset
coupling KMC. It uses no phase-space density claim.

## BVO5. Exact scope and unresolved transfer

This replaces COR's spatial regularity premise in d=1. In higher
dimensions a finite-perimeter set need not contain an essential open
ball with a radius bounded by its mass and perimeter. The one-dimensional
finite-interval argument is therefore not promoted to all dimensions.

The latest LBV/CBV notes provide BV bounds for specified **auxiliary
live observed densities**, with their shears, hidden anchors, native
weights and observation parameters retained. Those are not automatically
the actual unobserved weighted spatial measures BVO11. Neither their
bulk compactness nor BVO proves convergence or payment of the true
terminal/exit posterior. That identification is an open obligation.

Likewise a uniform upper ball-mass power alone cannot replace BVO8.
Two mutually singular full-support measures can have both upper and
lower power ball bounds. AJS improves the support constant; it does
not make that insufficient hypothesis into a density theorem.

One precise next action is to derive BVO8 uniformly for the **actual
old-source spatial populations**, or a decoder-specific substitute
with the same coarea conclusion, from the synchronized native field.
If the only BV bound grows with a regularization parameter, BVO10
specifies the exact positive power which the corresponding native
fidelity error must beat. No such comparison is claimed in this note.

## Source bindings

- AJS v1, `notes/challenge_adaptive_one_jump_polynomial_spatial_reachability.md`,
  blob `c7761ef94efc1f0a1952a82d8d8e441931441966`; separate written
  audit `audits/native_audit_adaptive_one_jump_spatial_reachability.md`,
  blob `b0a30a3c1d00b4090c2d5929433e40a31970e75e`.
- COR v1, `research/2026-11-15-continuation/notes/alternate_spatial_columns_and_actual_reachability_force_colored_overlap.md`,
  blob `3d17ea88e389a9af4124d16c2ca9294b9ff7e42a`, read in full.
- KMC v1, `research/2026-11-15-continuation/notes/alternate_first_product_reset_coupling_and_kinetic_class_closure.md`,
  read in full. Its actual reset marking and first-event reduction are
  not altered here.

The deterministic BVO1--BVO10 proof is self-contained apart from the
stated elementary one-dimensional BV/coarea theorem. It does not rely
on a claim of generic density regularization for measurable target rows.
