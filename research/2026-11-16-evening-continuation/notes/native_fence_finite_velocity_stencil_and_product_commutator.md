# The actual fence stencil and the product commutator it retains

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **FVS26**, version 2 (exact compact-stencil calibration).
Status: complete weak relation and finite-moment calibration;
independent audit requested. No native fiber-spread or density theorem.

The parent requested a direct PDE consequence of the common level
fence. The first part gives the exact finite-velocity relation, with
the original parent/source, all physical tails, and every exit state.
The second part shows why its bounded first-moment equations and weak
product comparison alone do not give spatial color communication.
That calibration is NOT an actual stable law: one additional positive
velocity test detects its failure. This distinction identifies a
specific missing use of the full generator.

## 1. Same actual population and its small defects

Use CLF26's unnormalized common-fence recent population, denoted here
by nu_i, i=0,1, and nu=nu_0+nu_1. Keep h fixed while deriving the
identities. Let mu_i be the ORIGINAL ordinary parents, m_i=pi_x mu_i,
m=m_0+m_1, and B_i=m_i tensor eta. The complete equation is

    d nu_i=A_t^*nu_i dt+h^(-1)(B_i-nu_i)dt-E_i,
    A_t=v dot grad_x+L_Q,                              (FVS1)

where E_i is the true POSTJUMP/continuous exit measure with bit i.
It includes CLF9's age-zero threshold-birth sink. The full source B_i
has not been replaced by the live-parent or survivor source. Work on
an interior physical-time interval after the original first births;
equivalently keep the original birth record and integrate the same
identities over it. Time boundary terms are stated below.

Let vartheta(t,x) be the SAME smooth spatial classifier from NLA's
native family, with 0<=vartheta<=1. It is distinct from the fixed
stopping threshold theta. NLA9 and nu<=nu_h give the actual budgets

    int |I-vartheta(t,x)| d nu_i dt <=C delta/h,
    int |I-vartheta(t,x)| d B_i dt <=C delta,
    E_0(total)+E_1(total)<=C delta/h.                 (FVS2)

Summation over i is understood in the first two lines. For the first
line use the exact recent path weight
L_h<=1+N/(a_*h), then NLA9's counted ordinary classifier error.
The source line uses vartheta's independence of the new receiver:
its B error is exactly the ordinary parent's spatial classifier error.
These bounds hold after the unchanged original-birth average. They
do not give a small classifier error at every chosen endpoint time.

## 2. One compact stencil, with full natural tails

Fix chi>=0 in C_c^infinity(R^d), positive on a ball, and put

    a(v)=(1,v_1,...,v_d),
    psi_k(v)=chi(v)a_k(v),       k=0,...,d,
    c_k=int eta(v)psi_k(v)dv,
    Sigma=int eta(v)chi(v)a(v) tensor a(v)dv.          (FVS3)

Sigma is strictly positive definite: a nonzero affine function of v
cannot vanish on the ball where chi eta>0. This is a literal product
SOURCE matrix, not a lower bound for current conditional fibers.

Each psi_k and each chi a_k a_l is a fixed bounded smooth compact
velocity test. Its complete natural generator is uniformly bounded:

    ||L_Q psi_k||_infinity
        +||L_Q(chi a_k a_l)||_infinity<=C_chi.          (FVS4)

For clarity, Q=q g(v+w)/g(v), g(v)=c<v>^(-d-sigma), with the exact
original increment-even bounded q. The ground identity is

    L_Q psi=g^(-1)L_q(g psi)-psi g^(-1)L_q g.

The second term is bounded by NLA's full Student potential bound.
On compact senders the first is bounded by paired second derivatives
and the full stable tail. At large senders the compact receiving
support makes L_q(g psi) bounded by C<v>^(-d-sigma), exactly canceled
by division by g. Thus FVS4 uses no coefficient derivative, no omitted
receivers, and no false boundedness or evenness of the natural row.
The same proof applies to the finitely many matrix-entry tests.

Define the positive symmetric matrix measure on physical spacetime

    A(dt,dx)=int chi(v)a(v) tensor a(v) nu_t(dx,dv)dt,
    A_B(dt,dx)=Sigma m_t(dx)dt.                        (FVS5)

All its entries and fluxes below are finite because their velocity
tests are compact. No unweighted velocity moment is needed.

## 3. Exact finite-stencil transport relation

Let F=nu_1-vartheta nu, a signed phase measure, and set

    r_k=int psi_k dF,
    J_(k,l)=int psi_k a_l dF,        l=0,...,d,
    s=m_1-vartheta m,
    e_k=int (L_Q psi_k)dF,
    e_k^exit=int psi_k(v)[E_1-vartheta(t,x)E](dt,dx,dv).
                                                               (FVS6)

In particular J_(k,0)=r_k. Every exit factor is evaluated at the
ACTUAL exit state. For a jump this is the receiver; for a continuous
hit it is the boundary state; immediate source exits remain included.

Since vartheta is independent of v, the collision operator commutes
with multiplication by vartheta exactly. Subtracting vartheta times
the total equation FVS1 from its color-one equation yields

    (partial_t-A_t^*)F
       =h^(-1)[B_1-vartheta B-F]
          -(partial_t+v dot grad_x)vartheta nu
          -(E_1-vartheta E).                         (FVS7)

Consequently, in spacetime distributions,

    A grad_(t,x) vartheta
        =e+h^(-1)(c s-r)-Div_(t,x) J-e^exit.          (FVS8)

This is the requested finite-velocity relation. In particular the
source is c(m_1-vartheta m)/h with the original ordinary m_i.
There is no derivative of a measurable row and no differentiated
conditional velocity posterior.

For a compactly supported smooth vector test zeta(t,x), FVS8 means

    int zeta dot A grad vartheta
       =int zeta dot[e+h^(-1)(c s-r)]
          +int D zeta:J-int zeta dot e^exit.         (FVS9)

On a closed time interval there is in addition the exact term
-[int zeta dot r]_(left)^(right) on the right. This term is retained;
FVS2 only pays it at endpoints selected by an explicit time average,
or when a separate pointwise classifier premise is available. For
the interior relation zeta vanishes at both endpoints.

Using FVS2--4 gives

    ||J||_TV+||e||_TV<=C_chi delta/h,
    ||s||_TV<=C delta,
    ||e^exit||_TV<=C_chi delta/h,

    |int zeta dot A grad vartheta|
            <=C_chi delta h^(-2) ||zeta||_(W^(1,infinity)).
                                                               (FVS10)

Thus JSG's polynomial choice h=delta^b, b<1/4, pays the complete
interior finite-stencil transport defect. FVS10 is signed weak control,
not total variation of A grad vartheta and not an Eulerian BV bound.

For a Borel limiting spatial color, A grad vartheta must NOT be
written without a trace/renormalization theorem. The exact usable
objects are the component currents and their distributional equations.
If color factorization holds exactly, their difference is a Leibniz
commutator with the exit trace still present. FVS8 is asserted here
only at the original smooth native stages.

## 4. What the product source supplies in the SAME equation

Rearrange FVS1 after summing colors:

    (B-nu)dt=h[d nu-A_t^*nu dt+E].                    (FVS11)

Test this against Phi_(k,l)(t,x) chi(v)a_k(v)a_l(v). For compact
temporal support, FVS4 and bounded velocity flux give

    |<A_B-A,Phi>|
       <=C_chi h ||Phi||_(W^(1,infinity))
                   +C_chi h E(total)||Phi||_infinity
       <=C_chi(h+delta)||Phi||_(W^(1,infinity)).      (FVS12)

For a closed time interval the bounded endpoint term
h[int Phi_(k,l)chi a_k a_l dnu]_(left)^(right) is also included.
It costs O(h); it has not been discarded. FVS12 requires no time
derivative of the source m and no independence of future coefficients.

Although Sigma is strictly positive, FVS12 is only a comparison
against fixed tests. Combining it with FVS8 would require paying

    (A_B-A) grad vartheta.                            (FVS13)

The derivative of the original classifier is not one of those fixed
tests. Replacing A by A_B in FVS10 therefore does NOT follow from
FVS12. The positive source matrix cannot be inserted into the left
side of FVS8 by weak convergence alone.

## 5. A balanced two-moment calibration of this precise limitation

The following is a PERIODIC MOMENT SYSTEM, not an actual kinetic
stable law. It obeys the mass and momentum stencil with a genuine
full-velocity source at the level of those two source moments, has
two spatially separated colors and zero exits, and satisfies the
weak product comparison. It shows that these finite equations and
their norm bounds alone do not supply the missing coercivity.

Work in d=1 on x modulo 2pi and take eta(v)=(2/pi)(1+v^2)^(-2),
so int eta=1, int v eta=0 and int v^2 eta=1. Choose a smooth pi-
periodic f>=0 which is zero on a fixed neighborhood of pi Z and
positive somewhere in each interval (k pi,(k+1)pi). Set

    A0=[mean_(0,2pi) f^2]^(-1),
    p(y)=A0 f(y)^2,                 mean p=1.

Choose one even cutoff chi_R, equal to one on [-R,R] and zero outside
[-2R,2R], with R large as specified below. Put

    c0=int eta chi_R,       c2=int eta chi_R v^2,
    Sigma=diag(c0,c2).

Both constants are positive, c0<1, and they tend to one as R grows.
Choose one small fixed kappa>0 so that

    c0+kappa^2 c2 p''>=c0/2,
    c0+2 kappa^2 c2 A0[f f''-(f')^2]>=c0/2,
    kappa^2 c2 ||p''||_infinity<=(1-c0)/2.           (FVS14)

For each integer N>=1 put h=kappa/N and define

    P_N(x)=c2 p(Nx),
    j_N(x)=-h partial_x P_N(x)=-kappa c2 p'(Nx),
    n_N(x)=c0+h^2 partial_xx P_N(x)=c0+kappa^2 c2 p''(Nx),
    A_N(x)=[[n_N,j_N],[j_N,P_N]].                     (FVS15)

Then c0/2<=n_N<=1-(1-c0)/2 and

    n_N P_N-j_N^2
       =c2 A0 f(Nx)^2
          {c0+2 kappa^2 c2 A0[f f''-(f')^2](Nx)}
       >=c0 P_N/2.                                   (FVS16)

Thus A_N is positive semidefinite, positive definite where f(Nx)>0,
and rank one with j_N=P_N=0 on the open zero bands. Its spatial mean
is exactly Sigma, the compact-stencil product-source matrix. The entries are
uniformly bounded and oscillate at frequency N, so their mean-zero
periodic primitives give

    ||A_N-Sigma||_(W^(-1,1))<=C/N=C h.                (FVS17)

Here and below norms are on any fixed compact time interval times
the circle, with stationary coefficients. Each A_N has a bounded-
velocity realization: use conditional mean j_N/n_N and variance
P_N/n_N-(j_N/n_N)^2, placing half of the mass n_N at each mean
plus or minus the square root of that variance. The inner velocities
are bounded by C sqrt((c2/c0)||p||_infinity). First choose R large
enough that this bound is less than R (c2/c0 stays bounded as R grows),
then choose kappa by FVS14. Thus chi_R=1 on these velocities.

Put the remaining positive mass 1-n_N at two fixed velocities
plus/minus V_out outside [-2R,2R], with weights chosen to have mean
flux -j_N. This is possible by choosing one finite V_out with
V_out(1-n_N)>=|j_N| uniformly. The total phase mass is exactly one,
its TOTAL velocity flux is zero, and the outer atoms contribute zero
to the cutoff stencil. Its exact compact-stencil matrix is A_N.
This is an algebraic phase measure, not a constructed trajectory law.

Let I_N(x)=1_{sin(Nx)>0}. Because p is pi-periodic, both colors have
source mass one half and TOTAL current phase mass one half (with normalized
circle measure). Define m_i=1_{I_N=i}, n_i=m_i n_N, j_i=m_i j_N,
P_i=m_i P_N. The jumps of I_N lie strictly inside the zero bands, so
there are no interface delta terms in their flux derivatives. Exactly,

    partial_x j_i=h^(-1)(c0 m_i-n_i),
    partial_x P_i=-h^(-1)j_i.                        (FVS18)

These are the stationary cutoff-mass/cutoff-momentum equations with
literal source B_i=m_i eta, zero bounded generator production for this
stencil, and ZERO receiving exits. The ordinary mass equation also
holds: total current mass is m_i and total flux is zero. Thus the same
full source moments c=(c0,0),
not two unrelated chosen source vectors, are retained in both colors.

Smooth I_N only within intervals of width epsilon/N about its jumps,
inside the fixed zero bands; call the resulting [0,1]-valued function
vartheta_(N,epsilon). Its ordinary-source and current errors are O(epsilon),
while

    A_N grad_(t,x) vartheta_(N,epsilon)=0              (FVS19)

IDENTICALLY. Epsilon may tend to zero faster than any prescribed power
of h. At any fixed positive spatial copy radius, the two high-frequency
colors converge weakly to equal halves, giving a positive coarse copied
Brier risk. The uncopied smooth classifier error tends to zero. These
facts demonstrate why FVS10 plus FVS12 and the first stencil equations
cannot alone turn the source matrix into actual gradient coercivity.

### The extra velocity test that detects the calibration

There is no claim that FVS18 completes the full kinetic equation.
Indeed choose the additional fixed nonnegative test
psi_2(v)=chi_R(v)v^2, with c_2=int eta psi_2=c2>0. On an open
zero band the inner current velocity is exactly zero and the outer
atoms lie outside the support of psi_2. Thus both its psi_2 moment
and its v psi_2 flux vanish.
The full kinetic equation there would require

    0=int L_Q psi_2 dnu+h^(-1)c_2 m.                  (FVS20)

But any structural bound |L_Q psi_2|<=C and unit total phase mass gives a
right side at least c_2/h-C, which is positive for small h. Thus
even a bounded-production third scalar test rules out this particular
moment calibration. For the actual positive lower row its production
at v=0 is itself positive, making the incompatibility stronger.

This is precisely the remaining constructive direction: exploit
simultaneous positive velocity production and the common-level
support quantitatively, beyond weak product convergence and the
first d+1 moment currents. FVS20 is not a proof of the native bad-
fiber estimate; it only shows why the calibration is not a native
counterexample and identifies the extra relation it fails.

## 6. Provenance and the honest closing boundary

The ordinary population's divergence-controlled positive tensor and
its conditional fiber-spread consequences are inherited, not new:

- FPI, `alternate_affine_compensated_integrability_from_exact_fiber_spread.md`,
  **33dc01e04581a0e1cd37b03fe72d82fba0ddb18b**, already proves the
  stopped full-row tensor implication with exact endpoint currents.
- BFT, `alternate_bad_fiber_tail_compensated_integrability_criterion.md`,
  **339731bd3e88a546ccd84b1d0ffb280cca129b25**, weakens the exact
  conditional slab premise to a quantitative bad-fiber tail. Its
  premise is still unproved here.
- OPF, `spatial_old_product_fibers_force_moment_ellipticity_and_label_rigidity.md`,
  **c4d9f88a7c9c197923d7311e15b0b13fe8a15364**, supplies genuine
  spread and label rigidity for RVP's SPECIAL independent-initial-
  velocity representation, not for the current unrestricted family.
- RCM, `relative_colored_moment_hierarchy_and_surviving_common_commutators.md`,
  **6a58bda45bad44d86055b78a5026950acd5591a7**, already isolates the
  common copied-moment commutators in the full relative hierarchy.

All four complete sources were read before freezing this note. No
external compensated-integrability theorem is invoked to establish
a new unconditional statement here. The new scoped calculations are
the CLF/NLA finite-stencil relation with its exact exits and polynomial
native error, the weak same-source product comparison, and the balanced
two-moment calibration plus its explicit failed extra test.

Further exact dependencies are NLA v2,
**a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**; CLF26 v2,
**6f65e33509a6873d008e67857737e565f2413e71**; JKS26 v1,
**4b2627d457b89d21a0e9c49580a8a56ea305fada**; and JSG26 v1,
**fec603e4fc0bc3c7fea53ef6d10cea0a79d1ff47**.

Neither a native exact-fiber spread estimate nor a payment of FVS13
has been obtained. The literal original product source, full generator,
and receiving exit measures remain the exact ones in FVS1.
