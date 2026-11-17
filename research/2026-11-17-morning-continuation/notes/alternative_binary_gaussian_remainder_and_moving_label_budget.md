# Binary Gaussian remainders and the moving small-mark label budget

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **BGR27**, version 2.
Status: same-prior auxiliary estimates and exact signed identities;
independent audit requested. No closure of the killed binary rectangle
or unrestricted target is claimed.

Version 1, blob `6a781c7675408f70c4f76e6bd3f6c326e0e73571`, is preserved.
This revision implements `/root/joint_current`'s source-scope correction:
PFF's raw-position premise is retained for its own natural cohort, while
GGF's original stopped cohort receives a direct full-phase layer-cake
proof from its own sharp W_j and O(alpha) fidelity. No raw-position
decoder is transplanted between these laws.

The fourth remainder is paired with the ORIGINAL Gaussian noise and
the ORIGINAL bit. This avoids estimating it under a widened observation
and then silently refitting that population. The resulting logarithms
are retained. A separate calculation pays only the pure variation of
the radial matrix label; it does not telescope a changing observation.

## 1. A Gaussian weighted-defect estimate

Let a finite measure of mass at most one carry a binary variable I and
an arbitrary latent Z. Add independent standard Gaussian noise xi in
R^N and observe Y=Z+C^(1/2)xi, where C is positive definite. Write

    u(Y)=P(I=1|Y),
    B=E[(I-u(Y))^2]=int P u(1-u),
    ell(B)=log(e/B),
    W_(k,a)(xi)=(1+|xi|^k) exp(a|xi|),
                  0<=a<=a_0, k>=0.                         (BGR1)

Zero-mass outputs have the usual arbitrary posterior convention. All
expectations are homogeneous finite-measure integrals. The case B=0
is interpreted by a limit.

For ANY 0<=D<=1 with E D=b, Gaussian tails give

    E[D W_(k,a)(xi)]
       <=C b ell(b)^(k/2) exp(C a sqrt(ell(b))).              (BGR2)

The constants depend only on N,k,a_0. No independence of D and xi is
needed. To prove this, split at T=C_N+A sqrt(ell(b))+4a_0. On |xi|<=T
use the mass b. On its complement use D<=1 and the Gaussian tail;
choosing a fixed sufficiently large A bounds the tail contribution by
C b^2. The bounded region supplies the displayed polynomial and
exponential factors. This proof also works for a subprobability measure.

The posterior binary logarithm satisfies the sharper joint estimate

    E[log(1/u_I(Y)) W_(k,a)(xi)]
       <=C B ell(B)^(k/2+1) exp(C a sqrt(ell(B))),             (BGR3)

where u_1=u and u_0=1-u. Indeed E(1-u_I)=2B. On
log(1/u_I)<=8 ell(B), elementary one-variable calculus gives
log(1/u_I)<=C ell(B)(1-u_I), so BGR2 applies. On the complement,
conditioning on Y gives

    E[log(1/u_I)^2; log(1/u_I)>8ell(B)]
                                <=C ell(B)^2 exp(-8ell(B)).

Use Cauchy--Schwarz and the uniform Gaussian second moment of W_(k,a).
This tail is smaller than the right side of BGR3. In particular the
extra logarithm is proved, not obtained by treating log(1/u_I) as a
bounded residual.

## 2. Exact fourth remainder with its original Gaussian likelihood

Let the physical increment map be w->Lw, and assume

    L^T C^(-1)L <=c_0 theta^(-1) R^(-2) Id,
    q(w)=q(-w),       0<lambda<=q(w)<=Lambda.                  (BGR4)

The actual q may depend on the entire latent history; conditional
averaging is not used to impose a state-only coefficient. For marks
|w|<=bR, let A_b=(1/2)int ww^T q(w) nu(dw). For each original color
the exact Gaussian observed small-mark equation has the GSP form

    S_C L_small^* mu_i
          =D^2:((L A_b L^T mu_i)*p_C)+F_i.                  (BGR5)

Put

    a=C_0 b/sqrt(theta),
    K=C Lambda b^(4-sigma) theta^(-2) R^(-sigma),
                                                        (BGR6)

and assume a<=a_0. The fourth-order paired Taylor formula gives the
following more precise domination than a widened Gaussian bound:

    |F_i(y)|
       <=K int p_C(y-z)
          W_(4,a)(C^(-1/2)(y-z)) d mu_i(z).                  (BGR7)

Here any latent variables determining q remain mixed with their own
z and tag. To verify BGR7, whiten the Gaussian. Its fourth derivative
at xi-t C^(-1/2)Lw is its ORIGINAL density at xi, times a polynomial
bounded by C(1+|xi|^4) and the likelihood factor
exp(a|xi|+a^2/2). The fixed a_0 absorbs the last constant. Integrating
|C^(-1/2)Lw|^4 against the complete small-mark measure gives exactly
the scale K. No receiving symmetry besides the original w-evenness
is invoked. This note does not apply BGR5 directly to a natural
noneven row without also retaining its ground correction and drift.

## 3. Binary pairings retain the small risk

Let P_i=mu_i*p_C, P=P_0+P_1 and retain the same u. The Brier first
variation in the direction (F_0,F_1) is exactly

    T_B(F)=int [u^2 F_0+(1-u)^2 F_1].                       (BGR8)

Combining BGR7 with BGR2 for D=(I-u)^2 yields

    |T_B(F)|
       <=C K B ell(B)^2 exp(C a sqrt(ell(B))).               (BGR9)

For 1<p<=2, put epsilon=p-1 and
R_p=int[P^p-P_0^p-P_1^p]. Its exact first variation is

    T_(R_p)(F)=p sum_i int[P^(p-1)-P_i^(p-1)]F_i.

Since 1-u_i^epsilon<=epsilon log(1/u_i), BGR3 gives

    |T_(R_p)(F)|
       <=C p(p-1)||P||_infinity^(p-1)
               K B ell(B)^3 exp(C a sqrt(ell(B))).          (BGR10)

This p-1 factor is a property of the BINARY gradient. It is not
obtained by subtracting two upper bounds for absolute density powers.
It also does not require a higher moment of latent position or velocity.
The Gaussian likelihood in BGR7 belongs to the same original population
as every posterior in BGR8--10.

In the weighted kinetic covariance of GSP, take R=r^(1/sigma) and a
copy amplitude theta comparable to b^(2-sigma). Then

    K<=C b^sigma/r,
    a<=C b^(sigma/2).                                    (BGR11)

The copy-amplitude loss theta^(-2) has been retained. Omitting it
would give the incorrect cutoff exponent 4-sigma at this step.

## 4. What a full logarithmic-width Brier budget pays

Suppose a finite parameter domain has measure at most C M, M>=2,
and the SAME risks satisfy int B<=C. Then, for fixed k and a<=a_0,

    int B ell(B)^k exp(C a sqrt(ell(B)))
       <=C_k [log(eM)]^k exp(C_k a sqrt(log(eM))).            (BGR12)

For a direct proof split at B=M^(-2). Above it the logarithm is at
most C log(eM), and int B is paid. Below it the function
x log(e/x)^k exp(Ca sqrt(log(e/x))) is increasing for sufficiently
small x, uniformly in a<=a_0; enlarge the structural constant for the
remaining compact range. Its value at M^(-2), multiplied by C M,
is dominated by the displayed bound.

Thus the complete logarithmic-width budget, supplied either by PFF
under its own stated cohort hypotheses or by the direct original-phase
argument BGR25--26 below, pays the normalized fourth remainder with
a factor of the form

    C b^sigma [log(eM)]^3
               exp(C b^(sigma/2) sqrt(log(eM))),             (BGR13)

provided the density-power inflation is uniformly bounded. GGF's
finite positive floor and p-1 choice provide such an inflation bound
on their declared parameter range. The appropriate original S/time
weights stay inside the integrals. Constants from an expanding physical
horizon, a changing copy amplitude, or a different cohort must be
retained separately; BGR13 alone is not a complete rectangle estimate.

## 5. The density-score term has a precise risk-moment bound

Here is a useful fixed-observation calculation. Suppose a bounded
scalar or matrix label A satisfies |A|<=M, and let A_i=E[A|Y,I=i],
A=E[A|Y], Delta=A_1-A_0. In whitened coordinates, Gaussian posterior
differentiation gives

    C^(1/2) grad u=-Cov(I,xi|Y),
    C^(1/2) grad A_i=-Cov(A,xi|Y,I=i),
    C^(1/2) grad log P=-E[xi|Y].                         (BGR14)

Consequently, with U=u(1-u),

    int P U |C^(1/2)grad Delta|^2 <=C M^2 B ell(B),
    int P U |Delta C^(1/2)grad log P|^2
                                      <=C M^2 B ell(B),
    int P |C^(1/2)grad u|^2/U <=C B ell(B).                (BGR15)

For the first estimate use the conditional covariance bound
|Cov(A,xi|I=i,Y)|^2<=4M^2 E[|xi|^2|I=i,Y], then

    int P U sum_i E[|xi|^2|I=i,Y]
                  =E[(1-u_I)|xi|^2],

and apply BGR2. For the second use conditional Jensen and the bounded
weight U(Y), whose integral is B. For the last, writing
m_i=E[xi|I=i,Y] gives |C^(1/2)grad u|^2/U=U|m_1-m_0|^2,
so the same weighted Gaussian moment applies. All expressions at
U=0 are defined by their zero limit.

These inequalities bound the previously isolated density-score term
by a risk times one logarithm. They do not manufacture a covariance
derivative or a favorable sign.

## 6. Exact signed scalar matrix identities, with the unsuppressed score

For transparent signs write one velocity direction. Suppose the
physical observed pair has diffusion flux P_i A_i, with A_i>=lambda_*,
and the backward copy subtracts theta P_i, 0<=theta<lambda_*.
Set g=partial_v log P, g_i=partial_v log P_i and
D=u A_0+(1-u)A_1. At positive smooth observations the exact
copy-minus-physical Shannon and Brier currents are

    J_H=-int P(Delta'+Delta g)u'
                -int P (D-theta)(u')^2/U,
    J_B=-2int P U(Delta'+Delta g)u'
                -2int P (D-theta)(u')^2.                  (BGR16)

The Shannon formula is BPF17. The Brier version follows by using
h(u)=u(1-u), h''=-2 in the same two integrations by parts. If
lambda=lambda_*-theta, their direct Young bounds are

    J_H<= (4lambda)^(-1) int P U |Delta'+Delta g|^2,
    J_B<= (2lambda)^(-1) int P U^2|Delta'+Delta g|^2.        (BGR17)

In a direction with Gaussian leverage at most c/R^2, BGR15 implies
an upper bound C M^2 B ell(B)/(lambda R^2). The logarithm and leverage
are actual losses. A vector/tensor version follows entry by entry,
with the fixed dimension factor and ellipticity gap retained.

For the power polarization there is the exact UNSUBTRACTED identity

    J_(R_p)=p(p-1) int P^p {
          (A-theta)g^2+A'g
          -sum_i u_i^p[(A_i-theta)g_i^2+A_i'g_i] }.          (BGR18)

It includes every sign. Replacing each power-current summand by a
separate upper bound is not an upper bound for BGR18. At p down to
one, J_(R_p)/(p-1) tends to J_H on fixed regularized jets.

At unit common auxiliary heat rate, the color-explained coefficient
potential Phi_1=int P U Delta^2 has the exact derivative

    -partial_tau Phi_1
       =2int P[U(Delta')^2-2Delta A' u'+Delta^2(u')^2].     (BGR19)

This is BPF19. In particular it has no pure density-score square and
need not be nonnegative. For p>1 the pure g^2 coefficient in its
polarized heat derivative is p(p-1) times the Phi_p integrand. These
facts remain after the improved fine face in GGF. BGR15 pays the score
absolutely with a risk moment, but does not turn BGR19 into a monotone
potential or remove BGR16's other terms.

## 7. The pure moving-cutoff label variation is paid by Brier risk

At one FIXED physical prior, define the normalized radial label

    A_R=(1/(2R^(2-sigma)))
                    int_(|w|<=bR) ww^T q(w) nu(dw).          (BGR20)

For almost every R, the exact radial derivative is

    partial_logR A_R=-(2-sigma)A_R
          +(b^(2-sigma)/2)int_(S^(d-1)) omega omega^T
                                        q(bR omega)domega. (BGR21)

Bounded measurability of q suffices by absolute continuity of its
radial integral; the actual latent history remains part of the label.
Write |A_R|<=M_b and |partial_logR A_R|<=M'_b, where both are bounded
by structural constants times Lambda b^(2-sigma), retaining the
allowed dependence on sigma. At a FIXED observation covariance,

    |partial_logR Phi_1|LABEL <=8 M_b M'_b B.                 (BGR22)

Indeed u and P do not move during this derivative, while
|Delta|<=2M_b and |partial_logR Delta|<=2M'_b.

For the BPF power polarization, the exact BPF5 algebra similarly gives

    |partial_logR Phi_p|LABEL
       <=8 M_b M'_b int P^p U+2M_b M'_b R_p.                (BGR23)

This is the derivative caused by changing the label, ONLY. The Gaussian
covariance, the underlying prior, and any focal latent map have been
held fixed. Their derivatives cannot be inserted into this notation.

For a cohort which has PFF5--6 for its OWN raw-position decoder, the
GSP full-phase copy has reconstructed raw position marginal X plus
independent Gaussian noise of size C sqrt(theta) R^(1+sigma).
Data processing gives B_phase<=B_position. On an alive submeasure,
homogeneity and minimization also give B_alive<=B_full without dividing
by its surviving mass. Thus PFF supplies the following integrated
label budget on that stated cohort:

    int |partial_logR Phi_1|LABEL dlogR dOmega
                                           <=C M_b M'_b.   (BGR24)

The log-width change is dz=-(1+sigma)dlogR, with the fixed amplitude
offset retained. At p>1, bounded density inflation and BGR12 pay the
extra entropy term in BGR23, retaining its p-1 and logarithmic factor.
No covariance-order comparison between two DIFFERENT A_R labels is
claimed. GSP's static countertest still applies to such a comparison.

GGF's ORIGINAL stopped q_s cohort does not automatically have PFF5's
natural-law raw-position decoder. Its needed budget instead follows
directly in full phase. Use its SAME clipped W_j, its sharp kinetic
modulus GGF5 and its own alive error

    int E[1_alive |clip(W_j(t,Z_t))-I|] dOmega
                                             <=C alpha+e_j. (BGR25)

Here dOmega is the declared finite original birth/time weight, with
the native bound retained; no time-by-time source normalization is
introduced. For z>=z_0, alpha z<=c_f, choose fixed small b_0>0 and
consider the full-phase level sets of clip(W_j) at b_0 alpha z and
1-b_0 alpha z, INTERSECTED WITH THE ORIGINAL CPB BOX containing the
alive prior. No sharp modulus of the cutoff field outside that box is
used. Exactly as in the PFF level-set argument, GGF5 separates
them in rho_0 by exp(-gamma z), with fixed 0<gamma<1 and b_0 sufficiently
small. At R=exp(-z), the Gaussian phase noise crosses that separation
with probability at most C exp[-c exp(2(1-gamma)z)]. The current true
phase lies in its original color's level set except on

    {1_alive |clip(W_j(t,Z_t))-I|>b_0 alpha z}.

Integrating this event over z before applying BGR25 is ordinary
nonnegative layer cake. It proves, on the SAME original stopped law,

    int_(z_0)^M int B_phase,alive(exp(-z)) dOmega dz<=C,
                        z_0<=M<=c_f/alpha.                    (BGR26)

At each fixed alpha declare the finite positive-floor family first,
then remove e_j and box errors; this also removes their appearances
in the sharp level-set separation. The fixed copy amplitude only
changes structural noise constants. This direct phase proof therefore
gives BGR24 and the BGR12 application for GGF without importing a
raw-X decoder from a different ground transform. It is the same
classifier/layer-cake mechanism as PFF, applied to the correct original
field and observation.

## 8. Remaining obligations and provenance

BGR9--13 are a same-prior binary fourth-remainder bound. BGR22--24
pay a genuinely identified moving-label term by the full Brier budget.
BGR15--19 leave an explicit risk-logarithm estimate and exact signs for
the interior density-score problem. To close a native rectangle one
still has to combine its full physical marks, copy dissipation,
coefficient heat variation, pure label variation, and GGF's joint
killed collision/exit contribution with compatible constants and all
four faces. This note does not supply that combination.

Sources read in full:

- GSP27 v2, `alternative_gaussian_small_mark_power_remainder_and_scale_potential.md`,
  blob `094d26f47151a5b4b26024487a78dfb04cc01000`.
- GGF27 v2, `alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
  blob `1586efce4a48fbcfa1844ca5ee67918e88cb2065`.
- BPF, `../../2026-11-09-signed-current/notes/binary_polarization_matrix_potential_fine_face_gate.md`,
  blob `36bbd00ea2d52419a69c013eb4575ab9efbee323`.
- GFT, `../../2026-11-09-signed-current/notes/gaussian_fixed_tensor_entropy_and_shear_geometry.md`,
  blob `b23ab2b0d716549e79b4621a2edfae7258285b9a`.
- PFF26, `../../2026-11-16-evening-continuation/notes/fourier_raw_position_fine_window_and_coarse_face_obligation.md`,
  blob `de00abb3341dcbd4479ec8f2f1173e73bf87e4e5`.

The Gaussian posterior identities and BPF signed heat identities are
inherited. The applications in BGR7--13 and the explicit variable-label
payment BGR21--24 are the new calculations here. Neither an auxiliary
estimate nor a successful parameter test is a target resolution.
