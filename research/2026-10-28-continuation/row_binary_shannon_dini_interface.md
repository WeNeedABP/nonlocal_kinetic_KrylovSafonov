# Binary Shannon entropy: actual radial errors and stopping information

Date: 2026-10-28. Author: `/root/row_budget`, using the exact tilted-label
edge identity communicated by `/root/counterprobe` and the root's Dini
label proposal. Status: complete auxiliary candidate; audit requested.
This extends BDC's quadratic calculation. It does not resolve the target.

## BSD1. Setting and conclusion

Use BDC's actual stable law, immutable binary tag I, triangular smoother
S_h, and unnormalized alive measures mu_i(t). Now kill at the actual
first exit from one fixed bounded phase box K, starting inside it; allow
an additional deterministic terminal kill. Assume a finite initial beta
moment for some 0<beta<min(1,sigma). Thus the exit measure kappa has

    integral log(1+|z|) kappa(dt,dz)<infinity.       (BSD1.1)

This follows from the stable maximal beta-moment estimate for the full
process up to the fixed time horizon. The alive measures are supported
in the closure of K. The exit state may lie outside K, and is not clipped.

Write p_h=S_h(mu_0+mu_1), q_h=S_h mu_1, b_h=q_h/p_h,

    D_h(t)=integral p_h b_h(1-b_h),
    H_h(t)=integral p_h [-b_h log b_h-(1-b_h)log(1-b_h)].

The convention is 0log0=0. Suppose

    integral_0^T integral_0^1 D_h(t) dh/h dt < infinity. (BSD1.2)

SCL plus LDB/LDN gives this hypothesis for the actual stopped sharp law,
as established in BDC1. No Dini bound for H_h is assumed or claimed.

The adverse part of the ORIGINAL arbitrary increment-dependent physical
jump operator is paid by C D_h/h, using one binary perspective and the
SAME triangular observation. The actual killing-information loss,
which is NOT bounded by the killed mass pointwise, satisfies

    integral_0^H K_h([0,T]) dh
       <= C_K H(1+log(1/H))
          +C H integral log(1+|z|) kappa(dt,dz),    (BSD1.3)

for 0<H<=1. Here C_K depends on the fixed alive box and structural
parameters. If the tag is phase-measurable at almost every alive time,
the nonnegative posterior relative-entropy dissipations in BSD5 below
have finite scale integral and a vanishing microscopic tail. The result
does not give full occupation entropy or a communication contradiction.

## BSD2. Polynomial lower bound for the reference triangular kernel

The SAME density g_h from SE satisfies, with some finite M and kappa=
d(1+2/sigma),

    c h^(M(1+1/sigma)-kappa)(1+|z|)^(-M)
                          <= g_h(z) <= C h^(-kappa), 0<h<=1. (BSD2.1)

Here is a direct lower-bound proof, so no variable-coefficient density
estimate or unverified heat-kernel tail comparison is imported.

At h=1 the reference Levy measure is the pushforward of
c(1-r) dr nu(dw) under (r,w)->(-rw,w), 0<r<1. Retain the finite jumps
with |w|>delta in three fixed, separated shear intervals

    I_1=[1/8,1/4], I_2=[3/8,1/2], I_3=[5/8,3/4],

where delta>0 is fixed. With positive probability there is exactly one
retained jump from each interval. Their shear times have densities
bounded below there; their mark densities are fixed positive multiples
of 1_(|w|>delta)|w|^(-d-sigma).

For any fixed r_i in these intervals and endpoint z=(x,v), choose the
third mark w_3=q freely and solve

    w_1+w_2+q=v,
    -r_1w_1-r_2w_2-r_3q=x.

The map (w_1,w_2)->(x,v) has determinant magnitude
|r_2-r_1|^d, uniformly bounded away from zero. Each solved w_i is affine
in q, with its scalar q coefficient bounded above and bounded away from
zero uniformly over these three shear intervals. Thus the forbidden
conditions |q|<=delta, |w_1|<=delta, |w_2|<=delta remove at most three
balls of uniformly bounded radius from q space. Choose one fixed large
ball B(0,R) whose volume is more than twice that total forbidden volume.
The admissible q-set inside it has one uniform positive volume, for
EVERY endpoint z and every allowed choice of r_i. Its size does not
shrink as |z| grows. On that set

    |q|<=R, delta<|w_i|<=C(1+|z|), i=1,2.

The change-of-variables formula therefore gives an endpoint density
at least c(1+|z|)^(-2(d+sigma)) for this three-jump event. Integrate the
shear times over the stated fixed intervals. The remaining independent
noise has positive probability in one fixed bounded ball. Convolution
with that part preserves a lower bound of the same polynomial form.
The event's positive probability is included in c. Hence g_1 has the
claimed global polynomial lower bound, for example with M=2(d+sigma).

Exact kinetic scaling from SE7 gives
g_h(x,v)=h^(-kappa)g_1(h^(-1-1/sigma)x,h^(-1/sigma)v).
Since h<=1, the lower bound in BSD2.1 follows. The upper bound is SE7.
The construction gives an a.e. density bound first; g_h is continuous,
so the inequality holds everywhere. Its logarithmic moment is finite,
uniformly for h<=1, by any fixed beta moment of the reference stable law.

## BSD3. Binary tilted-label edge identity and radial payment

Let Phi(u)=u log u+(1-u)log(1-u), with derivative log(u/(1-u)),
and let D_Phi(r||b) denote its Bernoulli relative entropy. As in BDC,

    a_h=E[k-c | O_h,alive] in [lambda/2,Lambda-lambda/2],
    e_h=Cov(I,k | O_h,alive),
    |e_h|<=(Lambda-lambda)b_h(1-b_h), c=lambda/2.

For each base z and increment w put

    r_h(z,w)=b_h(z)+e_h(z,w)/a_h(z,w).

This is the departure tag posterior under the nonnegative weight k-c,
so it lies in [0,1]. The full physical edge contribution to the convex
perspective integral R_h=integral p_h Phi(b_h)=-H_h is EXACTLY

    p_h a_h [D_Phi(r_h||b_h)-D_Phi(r_h||b_h')],    (BSD3.1)

where b_h'=b_h(z+(0,w)). This follows by differentiating p Phi(q/p):
the density derivative is Phi(b)-b Phi'(b), and the colored derivative
is Phi'(b). Subtract the departure variation from the receiving one.
Expanding the two displayed relative entropies gives precisely those
two terms. No source--receiver symmetry is used.

Split increments at rho_h=h^(1/sigma). For |w|>=rho_h retain the second
relative entropy in BSD3.1 as a nonnegative dissipation. The first is
paid by the elementary inequality KL<=chi-square:

    D_Phi(r||b)<=(r-b)^2/[b(1-b)],
    p_h a_h D_Phi(r_h||b_h)
          <= p_h e_h^2/[a_h b_h(1-b_h)] <= C p_h b_h(1-b_h).

The convention at b=0 or 1 is zero, since then e=0 and r=b. Thus its
integral over |w|>=rho_h is at most C D_h/h.

For |w|<rho_h use instead the exact decomposition

    -p_h a_h D_Phi(b_h||b_h')
                    +p_h e_h[Phi'(b_h')-Phi'(b_h)].          (BSD3.2)

The two half-kernel derivative argument in BDC2 applies separately to
q_h and p_h-q_h. Whenever both alive tags have positive mass, both
densities are positive and

    |D_v^2 Phi'(b_h)|
       =|D_v^2(log q_h-log(p_h-q_h))| <= C h^(-2/sigma).

Indeed |D^2 log f|<=|D^2f|/f+|Df|^2/f^2, and all three relative scores
are bounded by BDC2. If an alive tag has zero mass, all terms vanish.
Evenness of e_h(z,w) in w centers the last term of BSD3.2. Therefore

    |(1/2) integral_(|w|<rho_h) p_h e_h delta_w^2 Phi'(b_h) dz nu(dw)|
                         <= C D_h h^(-2/sigma)rho_h^(2-sigma)
                         = C D_h/h.                         (BSD3.3)

This small-increment estimate uses no inverse-posterior-variance loss.
The large-increment estimate survives exactly ONE such denominator
because the binary covariance has the stronger factor b(1-b).

## BSD4. Paying the ACTUAL stopping information

Let m_i(t)=mu_i(t,all). These masses are nonincreasing, and their losses
are exactly the tagged exit masses. For m_i(t)>0 and every observation o,
BSD2 and the bounded alive support give

    -log[ (S_h mu_i)(o)/p_h(o) ]
       <= C_K+C log(1/h)+C log(1+|o|)-log m_i(t).  (BSD4.1)

Indeed the numerator is bounded below by its mass times the minimum
of BSD2's lower bound over centers in K, while p_h<=C h^(-kappa).
Constants depending on K can absorb its radius. No lower bound for the
remaining branch mass m_i is assumed.

At a continuous exit sink of tag i the loss of H_h is the integral of
the left side of BSD4.1 against the exit-state observation
o=z+Y_h. At a killing atom use the same formula while linearly removing
the killed tagged measure, with its varying posterior and branch mass.
This follows from the exact derivative of binary entropy with respect
to deletion of tagged mass. The loss is nonnegative, but cannot in
general be bounded by a constant times the killed mass alone.

At a physical-time killing atom, the partially removed alive measure
still has support in the closure of K. Indeed the absolutely continuous
stable compensator gives zero probability of a velocity jump at any
fixed deterministic time; an atom of the exit-time distribution removes
the pre-exit alive state (or its continuous boundary limit). Actual
jump-exit sinks outside K belong to the nonatomic time part. Thus BSD4.1
continues to apply throughout the interpolation at every killing atom.

The reference logarithmic moment gives
E log(1+|z+Y_h|)<=C+log(1+|z|), uniformly for h<=1. The mass term is
also integrable, including atoms with the described interpolation:

    integral -log m_i(t) d[killed mass_i](t)
         = integral_(m_i(T))^(m_i(0)) -log u du <=1. (BSD4.2)

If a whole branch is exhausted, the improper integral at zero is still
finite. Integrating BSD4.1 over exits and then 0<h<H proves BSD1.3.
The exit logarithmic moment is the only unbounded-exit quantity used.

## BSD5. The nonnegative entropy energies and their microscopic tail

For a symmetric translation-invariant generator J put

    J_J(p,b)=integral p(z)D_Phi(b(z)||b(z+ell)) dz nu_J(dell).

Define two actual-control nonnegative terms

    J_small(h)=integral_(|w|<rho_h)
                   p_h a_h D_Phi(b_h||b_h') dz nu(dw),
    J_large(h)=integral_(|w|>=rho_h)
                   p_h a_h D_Phi(r_h||b_h') dz nu(dw).

The exact physical and auxiliary perspective identities, split as in
BSD3, yield

    (partial_t-partial_h)H_h
      =J_small(h)+J_large(h)+J_(M_h-B_h)(p_h,b_h)
                             -E_small(h)-P_large(h)-K_h,    (BSD5.1)

where |E_small|+P_large<=C D_h/h and P_large>=0. All identities retain
physical time and the same prior/smoother; no independent coefficient
posterior is substituted.

For fixed h>0 the logarithmic bounds BSD2/BSD4, the finite logarithmic
moments of the reference noise and actual exits, and the integrable
centered small-increment estimates justify the perspective chain rule.
In the large-increment logarithmic bounds, a factor -log m_i(t) is
always integrated with the corresponding departure tag weight:
p_h a_h r_h for i=1 and p_h a_h(1-r_h) for i=0. Their spatial integrals
are at most C m_i(t). Consequently the bound is C m_i|log m_i|,
not C times the total mass times |log m_i|. The latter would not be
justified near exhaustion of a branch.
Equivalently regularize the two tag densities by positive reference
densities, derive the identity on positive-h rectangles, and pass using
those bounds and nonnegativity of the retained entropy dissipations.
When a branch mass tends to zero, m_i|log m_i| and BSD4.2 handle the
endpoint and killing terms. This is not an unbounded-test assumption.

Suppose I is a function of the actual phase at almost every alive time.
Then H_h(t)->0 as h decreases to zero: BDC's quadratic trace D_h->0 and
the bound H_h<=C sqrt(D_h) imply this, followed by bounded convergence
in physical time. Integrate BSD5.1 over [0,T]x[epsilon,H], drop the
nonpositive initial and upper-h boundary terms, and use H_h<=log2.
Let epsilon decrease to zero. One obtains

    integral_0^T integral_0^H
       [J_small(h)+J_large(h)+J_(M_h-B_h)(p_h,b_h)] dh dt
      <=H log2+C integral_0^T integral_0^H D_h(t) dh/h dt
        +C_K H(1+log(1/H))
        +C H integral log(1+|z|) kappa(dt,dz).      (BSD5.2)

The right side tends to zero. Thus original unrestricted coefficients
admit a finite binary posterior-information current down to zero scale,
with a vanishing microscopic tail, on this actual stopped law. The
large-jump energy uses the tilted departure posterior r_h; it is not
silently relabeled as D_Phi(b_h||b_h').

## BSD6. What remains unproved

This result pays the binary Shannon interface despite the fact that
LDB does not give Dini integrability of Shannon uncertainty itself. It
also pays actual stopping information, which required BSD2--4 beyond
BDC's easier quadratic killing estimate. Both gains hold for arbitrary
increment dependence of the original coefficient along the actual law.

Neither proves absolute continuity of the phase occupation measure,
nor a uniform smallness of a fixed macroscopic reveal current. The
energy in BSD5.2 is integrated in dh without an extra h^(-sigma)
weight; it cannot directly be turned into finite-displacement spatial
communication by rescaling a sheared velocity jump. ARE's exact mixed
versus revealed boundary cancellation is still present. Excluding a
nontrivial spatial tag from these finite binary information currents
requires a further argument. No full-target conclusion is claimed.

Dependencies: BDC1--4; SE's triangular kernel scaling and commutator;
LDB/LDN for the quadratic Dini input. BSD3's tilted-label identity was
provided by `/root/counterprobe`; the reference polynomial lower bound
and actual killing-information estimate are proved here.
