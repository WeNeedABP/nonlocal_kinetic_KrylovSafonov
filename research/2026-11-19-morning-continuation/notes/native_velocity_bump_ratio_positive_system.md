# Original-velocity bump ratios give a positive transport system

Date: 2026-11-19 UTC. Author: `/root/native_law`.
Identifier: **BPM32**, version 1.
Status: original-coordinate auxiliary reduction; independent audit
requested. A switching occupation/finite-domain overlap theorem is
not proved in this note.

This uses a multiplicative compact velocity bump instead of a spatial
inf-envelope. Its spatial coordinate is always the ORIGINAL x. The
contact velocity stays inside a prescribed ball regardless of contact
height. A strictly positive piece of original full curvature and of
receiving gaps is retained. The clean linear transition estimate below
uses DISJOINT velocity balls; overlapping balls are not silently given
the same estimate.

## 1. An explicit compact bump with a full-tail subeigenfunction bound

Fix the structural parameters d, 0<sigma<2 and 0<lambda<=Lambda, and
write

    nu(dw)=|w|^(-d-sigma)dw,
    F(a)=lambda a_+-Lambda a_-,
    P^-f=(1/2)int F(delta_w^2 f)nu(dw),
    A_f=int |delta_w^2 f|nu(dw).

Choose once and for all

    psi_0(v)=(1-|v|^2)_+^4.

It is globally C^2, compactly supported in the closed unit ball,
strictly positive in the open ball, and has maximum one. Its first
two derivatives vanish at the boundary. Both P^-psi_0 and A_(psi_0)
are finite and continuous: uniformly bounded second derivatives give
the integrable |w|^2 bound near zero, and bounded compact support gives
an integrable full outer tail.

At a boundary point v, psi_0(v)=0 and every paired difference is
nonnegative. Consequently

    P^-psi_0(v)-(lambda/4)A_(psi_0)(v)
                   =(lambda/4)A_(psi_0)(v)>0.         (BPM1)

The last inequality is uniform over the compact unit sphere: a fixed
interior receiving ball contributes a uniformly positive amount.
Continuity therefore makes the left side nonnegative in a fixed
boundary neighborhood. Outside the support the same nonnegativity
holds directly. On the remaining compact interior, psi_0 is bounded
below by a positive constant. Thus some finite C_psi satisfies

    P^-psi_0-(lambda/4)A_(psi_0) >= -C_psi psi_0
                                  on all R^d.         (BPM2)

This is a full-tail estimate, including points arbitrarily close to
the support boundary. It is not obtained by dividing a Hessian bound
by a vanishing bump.

For B_k=B(a_k,r_k), put

    psi_k(v)=psi_0((v-a_k)/r_k),
    C_k=C_psi r_k^(-sigma),   J_k=int psi_k(v)dv>0.

The exact stable scaling gives

    P^-psi_k-(lambda/4)A_(psi_k) >= -C_k psi_k.        (BPM3)

All constants can depend on the fixed bump radii. No limit r_k to
zero is taken inside a uniform source statement.

## 2. Ratio envelopes and their precise finite domains

Let H>=0 be an extended lower semicontinuous function on a kinetic
strip. Assume the exact original lower-test supersolution inequality
of EPI32: for every finite smooth lower contact, with the test used
on small velocity marks and H on every outer receiver,

                         T H+P^-H <= A,              (BPM4)

where A>=0 is finite. This notation always means EPI10's patched
viscosity convention. It does not assert an equation at H=infinity.
The classical nonnegative ZBU fields satisfy the same premise before
their original source exit.

Put h=H+1 and define

    m_k(t,x)=inf_(v in B_k) h(t,x,v)/psi_k(v).         (BPM5)

Then m_k>=1. It is finite precisely when H(t,x,v) is finite for some
v in the OPEN ball B_k. At a finite value the infimum is attained
in the interior: h>=1 and psi_k tends to zero at the boundary, so
any bounded ratio sublevel lies in a compact interior velocity set.
The same observation proves lower semicontinuity of m_k in (t,x).
No phase-density or original boundedness assumption is needed.

At a minimizing velocity v_* write m=m_k(t,x), psi_*=psi_k(v_*).
Then

    h(t,x,v_*)=m psi_* >=1,
    h(t,x,u)>=m psi_k(u) for EVERY u in R^d.          (BPM6)

Outside B_k the second assertion uses psi_k=0 and nonnegativity.
In particular 1/psi_*<=m. This small but useful inequality keeps
the original additive source linear after division by the bump.

## 3. An original full-spacetime lower test, not a projected PDE guess

Suppose phi(t,x) touches m_k from below at (t_*,x_*), with finite
m=m_k(t_*,x_*). For ANY minimizing v_*, the function

                    Phi(t,x,v)=phi(t,x)psi_k(v)-1

touches H from below at (t_*,x_*,v_*). Indeed h>=m_k psi_k locally
in (t,x), globally in v, and phi<=m_k near the touching pair. Thus
Phi is a literal original spacetime test. Its transport derivative is

    T Phi=psi_*[phi_t+v_* . grad_x phi].             (BPM7)

There is no center/contact displacement and no velocity substituted
for an unrelated material derivative.

At that same original fiber let

    e(u)=h(t_*,x_*,u)-m psi_k(u)>=0,    e(v_*)=0,
    b_w=delta_w^2 H(t_*,x_*,v_*),
    a_w=m delta_w^2 psi_k(v_*),
    g_w=e(v_*+w)+e(v_*-w)=b_w-a_w>=0.               (BPM8)

The monotonicity slope of F is at least lambda, so

    F(b_w)>=F(a_w)+lambda g_w.

Use this first on the OUTER marks of BPM4. On its small test marks
the paired difference is exactly a_w. Let the patched radius
decrease to zero. The nonnegative gap integral increases, while
the complete bump integral is finite. It follows that

    psi_*[phi_t+v_* . grad phi]+m P^-psi_k(v_*)
                      +(lambda/2)int g_w nu(dw)<=A.  (BPM9)

In particular the COMPLETE gap integral is finite. Since
|b_w|<=|a_w|+g_w, the original A_H is also finite at this contact.
This passage does not suppose an original pointwise Hessian bound
for the extended H.

We may therefore use the stronger elementary inequality

    F(b)>= (lambda/2)|b|
           +[F(a)-(lambda/2)|a|]+(lambda/2)g,
                  b=a+g, g>=0,                     (BPM10)

which follows from the preceding slope bound and |b|<=|a|+g.
Combining BPM3, BPM7 and BPM10 gives

    psi_*[phi_t+v_* . grad phi]
      +(lambda/4)A_H(t_*,x_*,v_*)
      +(lambda/4)int g_w nu(dw)
         <= A+C_k m psi_*.                          (BPM11)

After division by psi_*,

    phi_t+v_* . grad phi
      +(lambda/(4psi_*))A_H
      +(lambda/(4psi_*))int g_w nu(dw)
         <= (A+C_k)m.                               (BPM12)

The original full curvature and every original receiving gap are
nonnegative reserves. Their factors are strengthened, rather than
weakened, when the minimizing bump value is small.

## 4. Clean linear coupling to disjoint velocity balls

Take a FINITE family of balls with pairwise disjoint closed supports.
For k!=l set

    D_kl=|a_k-a_l|+r_k+r_l,
    kappa_kl=D_kl^(-d-sigma),
    c_kl=(lambda/4)kappa_kl J_l>0.                  (BPM13)

At the contact in B_k, every u in B_l has |u-v_*|<=D_kl, while
psi_k(u)=0. Hence e(u)=h(u)>=m_l(t_*,x_*)psi_l(u), and

    int g_w nu(dw)
       =2 int e(u)|u-v_*|^(-d-sigma)du
       >=2 sum_(l!=k) kappa_kl J_l m_l(t_*,x_*).    (BPM14)

If one of these m_l is infinite, the left side is infinite,
contradicting BPM9. Thus at every finite LOWER-TEST pair for m_k,
every receiving m_l is finite at the exact same original (t,x).

Spend half the gap reserve in BPM12 on BPM14 and use psi_*<=1.
The resulting precise positive system is

    phi_t+v_* . grad phi
      +sum_(l!=k)c_kl m_l
      +(lambda/(4psi_*))A_H
      +(lambda/(8psi_*))int g_w nu(dw)
        <= (A+C_k)m_k.                              (BPM15)

Discarding the displayed nonnegative original reserves and using
v_* in B(a_k,r_k) yields the familiar first-order form

    phi_t+a_k . grad phi-r_k|grad phi|
           +sum_(l!=k)c_kl m_l <=(A+C_k)m_k.         (BPM16)

It is essential that BPM15 comes BEFORE the lower bound on the
drift. It identifies an actual minimizing velocity at the original
fiber. The uncertainty radius r_k does not grow with m_k.

This is a positive finite-mode transport system with fixed rates.
For example, writing its jump generator as
sum c_kl(m_l-m_k) only changes the displayed diagonal multiplication
term. It does not by itself construct a switching process or prove
an occupation theorem for arbitrary admissible drifts.

For OVERLAPPING balls, the same calculation must subtract
m_k psi_k from h on the receiving ball. After division by psi_*
that subtraction can cost m_k/psi_* and hence m_k^2. No linear
all-overlapping-ball statement is claimed. Any desired finite
collection of separated velocity cones can instead be used directly.

## 5. Classical prelimit, original common row, and the remaining law step

At a fixed classical stage h=1+h_(i,n), the ratio minima are locally
Lipschitz in (t,x) on bounded-height sets. Their minimizing velocities
stay in a compact interior part of B_k. At a differentiability point,
the time and spatial derivatives of h/psi_k equal those of m_k for
EVERY active branch. Thus BPM15 holds there for every active minimizing
velocity, with the original source and receiving values intact.

The same proof can retain the original row k_n at that original
contact before replacing it by the extremal lower bound. In the
native pair, h_(0,n),h_(1,n) share that one original pointwise row.
However, their two ratio minimizers generally have different original
velocities. Evaluating k_n at those two points does NOT make the
two resulting projected drifts or receiving weights identical.
BPM16 deliberately states only the uniform system that follows.

An actual auxiliary experiment may use a mode chain with constant
rates c_kl, original spatial path X, and a selected velocity in B_k
between mode jumps. To use it rigorously one must prove its source
ledger by the deterministic finite-stage straight-flight/Euler
comparison BEFORE any contact-tie averaging, and then identify its
honest source stopping and conditional restart. A convexified drift
cannot simply be declared to be one of the original minimizing
velocities. Receiving is examining this path construction separately.

Such an auxiliary process is not automatically the original physical
kinetic jump law: its mode is a velocity-ball label, and its spatial
speed is a selected original velocity. Any later statement must retain
that distinction. The advantage supplied here is the exact original
spatial coordinate, a fixed velocity uncertainty, a linear source,
and the positive original receiving coupling in BPM15.

## 6. What this does and does not resolve for EPI32

At a finite lower-test pair for one m_k, the full original curvature
and receiving integral are finite. In particular H is finite for
almost every original velocity on that same (t,x) fiber, recovering
EPI15 without a spatial prox map. Its finite projection has not been
enlarged: BPM5 is a literal infimum at the original x.

The drift cones in BPM16 can be chosen to span all spatial directions.
For instance, separated balls centered at suitable multiples of the
positive and negative coordinate vectors give uniformly nonzero
speeds in those directions. The new possible next step is an actual
finite-mode source/occupation or common-capacity argument for this
positive system, with every selected original coordinate retained.

It remains invalid to conclude that a merely bounded drift close to
each prescribed velocity has a uniform endpoint density, or that a
single crossing of two selected spatial paths occurs at a time with
finite complete original velocity fibers for both colors. The source
above is a resource for proving such an overlap; it is not the overlap
itself. The original pair's common-row provenance may be needed for
any stronger theorem.

## 7. Exact inputs and provenance

- EPI32, `native_extended_native_potential_supersolutions.md`, blob
  `5ff5bb53f8b2224129023dda5f0f5a8d09023981`: full-spacetime native
  Gamma limits, original patched lower-test inequality, and disjoint
  finite domains. The complete source was read; this note also states
  its supersolution premise independently in BPM4.
- ZBU32, `native_zero_birth_union_source_budget.md`, blob
  `13364903477669cc33c67f721b252a011b191c57`, matching audit
  `8cdb95cbcb92dc3cb72bc585b2434829d8358900`: legal nonnegative
  classical fields, the structural original source and true exits.
- LRS32, `receiving_constant_lower_row_contact_source.md`, blob
  `83d0d9c242c1f88cb2d42d2ff8632b2f689086c8`, matching audit
  `a65c0c3c9d87df9fcb88f97407fb570c4ab1df9a`: the related
  height-sensitive original negative-curvature comparison. BPM uses
  a compact multiplicative bump rather than LRS's phase quadratic.

The new reduction here is the globally lower supporting function
m_k psi_k, its compact-bump full-tail subeigenfunction estimate, and
the linear positive system with simultaneous original curvature and
receiving-gap reserves. No first-ever novelty claim is made.
