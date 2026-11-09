# Dyadic segment radii have summable population-selection faces

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: DRS.
Status: auxiliary exact current identity and regularized pressure;
independent audit requested. The unrestricted target remains unresolved.

## 1. Exact setting and the distinction being tested

SSR, `actual_segment_tensor_source_and_aligned_clock.md`, Git blob
`8f47f6ada11c42eeccc6981fd85bf13532666ea2`, realizes each finite positive
segment tensor as a genuine marked receiver source of ONE conservative
actual kinetic law. SLC,
`segment_source_finite_positive_log_clock.md`, Git blob
`6f839e31065f19a7f1d23f904088410ed41dde6e`, pays the positive normalized
phase-source contribution using its exact incoming/outgoing squared
errors. Neither requires a state-only row or identifies the two tags'
conditional coefficients.

SSR fixes its radius before differentiating the copy horizon. This note
allows a countable piecewise constant radius and retains its selection
faces explicitly. Their payment concerns the POSITIVE POPULATIONS and
information currents. It does not telescope the normalized segment
tensor, delete the original complementary large-jump action, or reverse
JSC's coefficient-potential obstruction.

Use SSR's actual law, initial immutable tag, reflected kinetic copy,
and one deterministic nonnegative smooth f with integral at most
1-vartheta, where 0<vartheta<1. On the finite physical horizon [0,T]
all the original predictable rows have the fixed even stable bounds.
Let R_* in (0,1], set R_j=R_*2^(-j), and construct SSR's weight
W_j(t,tau) for every j>=0, using the SAME underlying physical law.
The radius-j source has predictable rate at most

    abar_j=c_a R_j^(-sigma),
    c_a=lambda |S^(d-1)|/[2(2-sigma)].                 (DRS1)

Fresh thinning marks for countably many channels can be adjoined on
one product probability space. They do not change the physical path
or its immutable tag. Only finitely many bands enter any calculation
with a positive copy floor; the infinite-band assertion below follows
by summable measure bounds, not an unproved joint finite-rate claim.

Write rho_j^i(t,tau) for its actual weighted phase population and mu_t^i
for the ordinary tagged phase law. All rho_j have the original tag
masses pi_i and the componentwise floor rho_j^i>=vartheta mu_t^i.
SSR14--15 give, uniformly in t and tau,

    sum_i ||rho_j^i-mu_t^i||_TV <= C_f R_j^(sigma/2),
    C_f=||f||_2/sqrt(c_a).                            (DRS2)

Total variation denotes its full mass, without a factor one half.
Every common independent observation contracts this bound.

## 2. The actual radius-selection measures are summable

Choose ANY strictly decreasing copy boundaries
H=tau_0>tau_1>...>0 with tau_j ->0. Use radius R_j on

    B_j=(tau_(j+1),tau_j].

Let rho^i(t,tau)=rho_j^i(t,tau) there. At tau_j, j>=1, the lower-copy
side uses rho_j and the upper-copy side uses rho_(j-1). Since
D=partial_t-partial_tau, its distributional selection source is

    Sigma_j^i(t)=rho_j^i(t,tau_j)-rho_(j-1)^i(t,tau_j),
    Sigma_sel^i=sum_(j>=1) Sigma_j^i(t) dt delta_(tau_j).
                                                               (DRS3)

This is a signed measure, not a favorable source assumed to vanish.
Each Sigma_j has zero total mass separately for each tag. By DRS2,

    sum_i ||Sigma_j^i(t)||_TV
       <= C_f[R_j^(sigma/2)+R_(j-1)^(sigma/2)],

and therefore

    sup_(t<=T) sum_(j>=1) sum_i ||Sigma_j^i(t)||_TV
       <= C_f C_sigma R_*^(sigma/2),
    C_sigma=(1+2^(-sigma/2))/(1-2^(-sigma/2)).          (DRS4)

In particular the entire selection measure has variation at most
T C_f C_sigma R_*^(sigma/2). This estimate is independent of the
number of scales and their spacing in tau. It remains valid after
the joint phase copy or its spatial projection, evaluated at each
actual interface horizon tau_j.

Inside each open band, the FULL phase source is exactly SSR16,

    f(tau)[g_j^i(t,tau)-m_j^i(t,tau)],                 (DRS5)

where g_j is the true POSTbirth divided by abar_j and then copied,
and m_j is its true incoming rate-weighted partner divided by
abar_j and then copied. Thus 0<=m_j^i<=p_i, where p_i is the copied
ordinary phase law. The total tagged masses of g_j and m_j agree.
The other physical term is the W_j-weighted ORIGINAL row. The
extra row from a separate diagonal likelihood is not added again.
The spatial projection of DRS5 is zero. The spatial selection
measure in DRS3 generally is not zero and is retained.

## 3. Complete signed spatial currents, including all interfaces

Let E_j^X(t,tau) be the binary square information of the copied
spatial population rho_j, and E^X that of the copied ordinary law.
For positive-copy times all usual spatial cutoffs are first removed
at each fixed radius, using SSR's genuine weighted local-moment
construction. Define the adaptive complete current on a positive
copy rectangle by the sum of these fixed-radius currents over its
finitely many bands.

For a rectangle [t_*,T] x [epsilon,H], with epsilon>0 not a band
boundary for convenience, and w(t,tau)=exp[-a(t-t_*+tau)], a>0,
the exact identity is

    W_ad,w = B_w(E_ad^X)
       -sum_(epsilon<tau_j<H) int_(t_*)^T
          w(t,tau_j)[E_j^X(t,tau_j)-E_(j-1)^X(t,tau_j)]dt.
                                                               (DRS6)

B_w is the full four-face functional: terminal physical face minus
initial physical face, plus lower copy face minus upper copy face.
There is no bulk weight derivative because Dw=0. DRS6 follows by
summing the fixed-band identities; equivalently D E_ad^X contains
the displayed jumps with the sign in DRS3. At epsilon equal to a
boundary one takes the specified one-sided trace, with the same
result after assigning that interface to one side consistently.

The binary perspective is Lipschitz in its two colored densities
with coordinate derivatives of absolute value at most one. Thus
the jump of E_j^X is at most the corresponding TV bound in DRS4.
The four OUTER faces differ from those of the ordinary law by
at most C_f R_*^(sigma/2) per information value. Consequently

    |W_ad,w-W_ord,w|
       <= [4/a+(T-t_*)C_sigma] C_f R_*^(sigma/2).     (DRS7)

The precise finite side lengths can improve this harmless constant.
The bound is uniform in epsilon and in the number of bands. Since
the interface series is absolutely convergent, and the outer
information faces have their actual zero-copy limits, DRS6 also
defines the complete signed limiting current as epsilon ->0.
It is not an assertion about its positive part or absolute spatial
integrand. At the lower face, DRS2 tends to zero as j ->infinity;
the ordinary approximate-identity information limit then suffices.
No zero-copy Lebesgue density is assumed.

## 4. The normalized phase selection cost is also explicit

Let E_j(t,tau) be the JOINT phase information, and
r_j=pi_1-E_j its Bayes squared risk. Fix eta>0. In each open band,
SFC and SSR give

    D E_j=T_j+S_j,
    S_j=f(tau) int[2b_j(g_(j,1)-m_(j,1))
                           -b_j^2(g_j-m_j)].         (DRS8)

Here T_j is the genuine passive residual current of the weighted
original row with the reference additive copy subtracted. By the
exact SLC squared-error identity,

    S_j=f(tau)[Err_(m_j)(b_j)-Err_(g_j)(b_j)]
       <= f(tau) Err_p(b_j)
       <= f(tau) r_j/vartheta.                       (DRS9)

The cancellation of total tag mass in the first equality is exact.
Neither g_j nor m_j has to have the ordinary tag proportions, and
the source can retain the initial tag in its predictable row.

On a kinetic diagonal t=L-tau, the derivative inside each band is

    d/dtau log(r_j(L-tau,tau)+eta)
                         =(T_j+S_j)/(r_j+eta).       (DRS10)

At a band boundary the logarithm has its ACTUAL one-sided jump,
not the derivative of the perspective evaluated at a chosen side.
The mean value theorem and DRS2 give

    |log(r_j+eta)-log(r_(j-1)+eta)|
       <= C_f[R_j^(sigma/2)+R_(j-1)^(sigma/2)]/eta.   (DRS11)

Sum DRS10 from a positive fine floor epsilon to H and retain all
intermediate jumps. Using DRS9 and then DRS4 gives

    sum_bands int T_j/(r_j+eta) d tau
       >= log[(r_coarse+eta)/(r_fine+eta)]
          -(1-vartheta)/vartheta
          -C_f C_sigma R_*^(sigma/2)/eta.            (DRS12)

Coarse and fine are at physical times L-H and L-epsilon. This
inequality can be integrated over a terminal-time interval; the
selection allowance is multiplied by that interval's length.
It does not replace those actual endpoint strips by same-time
faces. The physical initial and terminal faces remain as in DRS6
when a rectangle, instead of diagonals, is used.

Thus varying the radius need not create an unpaid information
selection term. Its payment uses closeness of the actual weighted
populations to the SAME ordinary law, not smooth dependence of the
kernel or a derivative of its normalized tensor.

## 5. Compatibility with the exact native raw-field limit

Now use SSR6's precise raw TSC law and original sharp profile on
[0,3], with compact balanced initial tags. All structural constants
in this section are those of that law; it is not an original MRP
martingale law. The same clipped raw field and every true source
future are retained.

SSR25--27 are uniform over 0<R<=1. In particular, for each fixed
copy horizon and its selected radius, the weighted phase deficit
and full raw absolute-curvature integral are O(alpha). Integrating
over a copy interval of length at most H keeps O(H alpha): use
Tonelli and the bound at each fixed tau. No estimate for a radius
chosen from the future of the physical path is being asserted.

Take H=1 and terminal times L in [2,3]. The weighted beta moments
are uniform in j, alpha and tau, by the same normalized true-source
moment argument as SSR26. A fixed compact retains a positive
amount of each balanced tag. Positivity of the unit phase-copy
kernel then gives the uniform coarse lower bound

    r_0(L-1,1)>=c_*>0,              2<=L<=3.          (DRS13)

This is overlap CREATED BY THE INDEPENDENT COPY, not actual physical
communication.

For each fixed alpha and R_*, choose a sufficiently small positive
copy floor epsilon, avoiding interfaces, so that

    int_2^3 r_ad(L-epsilon,epsilon)dL <= C alpha.     (DRS14)

One justification uses the continuous bounded clipped raw field as
an admitted predictor under the ordinary law, its known O(alpha)
phase error, and the approximate-identity copy. The adaptive
population differs from that ordinary law by O(R_j^(sigma/2)) on
the fine band; this error tends to zero with epsilon. Thus it can
also be made at most alpha. Dominated convergence and the shifted
physical interval give DRS14. No rate relating epsilon to alpha
or to a native Hölder modulus is claimed.

Choose a fixed 0<theta_0<1, eta=alpha^(theta_0), and

    R_*=alpha^p,               p sigma/2>theta_0.    (DRS15)

The radius-selection loss in DRS12 tends to zero. Jensen applied
to the fine logarithm, DRS13 and DRS14 give

    int_2^3 sum_bands int_(epsilon)^1
        T_j(L-tau,tau)/(r_j(L-tau,tau)+eta) d tau dL
                  >= theta_0 log(1/alpha)-C-o(1).    (DRS16)

The raw-field insertion term from RIC, when used, costs only
C alpha/eta=C alpha^(1-theta_0) after integration over these
bands, since SSR's full raw curvature budget is uniform in R.
Thus the same receiver/posterior commutator obligation survives
with a paid radius selection and a paid finite source clock.
This does not itself bound that commutator.

## 6. A matched-scale choice, and what is still not proved

For example take tau_j=H 2^(-j sigma). Then the selected radii
satisfy R_j=R_*(tau_j/H)^(1/sigma). Hence the original segment radius
tracks the natural velocity observation scale, with a fixed ratio
R_*/H^(1/sigma), while all source, selection and information faces
remain paid as above. Other deterministic copy partitions are
allowed and need not follow this relation.

This result does NOT control
R_j^(sigma-2) J_(R_j), its coefficient potential, or the signed
complementary tail in the physical forward equation. JSC's actual
forward-null annular example remains valid. A normalized tensor
can have order-one scale oscillations while its compensated source
population is close to the ordinary law: these are different
quantities. Inserting DRS7 or DRS12 in a tensor-potential telescope
without a new identity would be invalid.

The next mathematical action is now specific: use SSR's exact
incoming-covariance/POSTtensor pair in the adaptive copied current,
retain the complete core-plus-tail action and RIC/LCV's covariance
term, and seek a signed estimate for that term. DRS pays a previously
unlisted radius-selection interface but does not supply the missing
physical current estimate or resolve the target.
