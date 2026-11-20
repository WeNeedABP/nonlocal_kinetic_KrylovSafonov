# Reverse Stein concentration at the actual receiver

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **RSC34**.
Status: proved from the exact stationary reversible SDR construction;
independent audit requested. This closes the intermediate Stein-velocity
tail in a receiver-core Gaussian classifier. It does not prove native
spatial separation or discard any true receiver tail.

## RSC1. Exact inherited construction and mark conventions

The source is
`research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
Git blob **ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4**,
especially SDR3--6. Its audit is **50bf746595f4767f3edd423172babf6713d99673**.
For almost every parameter f in the actual-atom covering measure, it
constructs a stationary reversible continuous process Z on the whole
real line with invariant density p_f=f gamma, structural bounds
0<c<=f<=C, and exact martingale problem

    dZ_t=-(1/2)Z_t dt+dM_t,
    d<M>_t=tau_f(Z_t)dt,     ell I<=tau_f<=L I.          (RSC1)

No uniqueness or Markov property of the limiting process is assumed.
Reversibility and stationarity are full finite-dimensional path-law
identities, not only identities of two-time covariances.

Let Q denote the original exogenous clock mark. The transported physical
row variance theta is structurally comparable to Q:

    c_- Q<=theta<=c_+ Q.

The actual continuous Stein realization of that original endpoint is

    W_s=sqrt(theta s) Z_(log s),  0<s<=1; W_0=0.         (RSC2)

Its endpoint law is the unchanged Gaussian-tilted original row law.
It is attached by disintegration conditional on W_1, so the original
physical endpoint and all physical future evolution stay unchanged.
SDR6 ensures that the exceptional f set is met at no actual atom.

## RSC2. Conditional reverse concentration, with no Markov premise

For the reversed process R_t=Z_(-t), t>=0, stationarity and reversibility
show that its path law equals the forward stationary law. Consequently
R satisfies RSC1 in its natural forward filtration, including its initial
value R_0. Variation of constants gives

    R_t=e^(-t/2)R_0+int_0^t e^(-(t-u)/2)dN_u,
    d<N>_u=tau_f(R_u)du,                                (RSC3)

where N is a continuous martingale. This follows directly from the
reversed martingale problem; it does not assert a reversed Brownian
coordinate or a conditional Gaussian transition law.

For t=log(1/s), RSC2--3 imply the EXACT identity

    W_s-s W_1
      =sqrt(theta) s int_0^(log(1/s)) e^(u/2)dN_u.       (RSC4)

For any deterministic vector xi, the scalar martingale on the right has
quadratic variation at most

    L theta s^2 |xi|^2 int_0^(log(1/s))e^u du
      =L theta s(1-s)|xi|^2.

The exponential supermartingale inequality, conditional on the initial
sigma field of R, therefore gives

    E[exp(xi.(W_s-sW_1)) | W_1,f,theta]
       <=exp[(L theta/2)s(1-s)|xi|^2].                  (RSC5)

One may first stop the continuous martingale and then use Fatou;
the deterministic bracket bound also gives uniform integrability.
Conditioning only on W_1 follows by the tower property. A nontrivial
initial germ does not affect this argument. At s=0 and s=1 the residual
is identically zero, so the endpoint conventions hold by continuity.

Optimizing the exponential bound coordinate by coordinate yields

    P(|W_s-sW_1|>z | W_1,f,theta)
       <=2d exp[-c_d z^2/(L theta s(1-s))].             (RSC6)

The conditional assertions hold for p_f-almost every endpoint, exactly
what is needed for disintegration onto the original endpoint. They
remain valid after retaining the original incoming history and the full
exogenous clock: the auxiliary path is sampled conditional only on its
original row and endpoint. In particular no independence between the
physical receiver height and W_1 has been assumed.

## RSC3. The actual receiver-referenced Schur geometry

Use a physical lag r and the original strictly future clock moments
S_j=int_0^r u^j dS_u. Set

    q=Q(1-s), beta=S1/(S0+q),
    D_q=S2-S1^2/(S0+q),        0<=beta<=r.              (RSC7)

The independent observation has actual unsheared covariance

    2b [[S2,-S1],[-S1,S0+q]] tensor I_d.

After the output shear (y_x,y_v)->(y_x+beta y_v,y_v), its spatial noise
is a centered independent Gaussian of covariance 2bD_q I_d.
For a physical sender (x,v_pre), receiver v_post=v_pre+W_1, and actual
intermediate latent velocity v_pre+W_s, the sheared spatial coordinate
is exactly

    x+beta[(1-s)v_pre+s v_post]
        +beta(W_s-sW_1)+G_(2bD_q).                     (RSC8)

The elementary inequality

    beta^2 Qs(1-s)=s beta^2 q<=D_q                      (RSC9)

follows from S1^2<=S0 S2. Indeed
D_q=(S2-S1^2/S0)+(S1^2/S0)q/(S0+q), whose second term is
at least beta^2 q. Thus, conditional on the actual endpoint and row,
RSC5 and independence of the observation Gaussian give

    E exp[xi.(beta(W_s-sW_1)+G_(2bD_q))]
       <=exp[(b+C_*)D_q |xi|^2],                       (RSC10)

where C_* depends only on the SDR ellipticity and variance-comparability
constants. The correct scale is (b+C_*)D_q, generally NOT bD_q.
The actual Stein bridge noise cannot be given the small artificial
observation coefficient b. Its clock geometry nevertheless has the
same Schur complement D_q.

If both actual sender and receiver velocities have length at most V_*,
the conditional mean in RSC8 lies within rV_* of x. Hence two spatial
receiver sets at distance delta_x with 2rV_*<=delta_x/2 admit a common
nearest-set classifier whose error, on this same endpoint fibre, is
at most

    C_d exp[-c_d delta_x^2/((b+C_*)D_q)].                (RSC11)

There is no restriction on the intermediate velocity W_s and no extra
intermediate-velocity tail. Bounds for a smaller endpoint core must still
retain the actual omitted sender/receiver mass.

## RSC4. Arithmetic-height Jensen transfers the literal population

Let F be any nonnegative convex decreasing height feature, bounded by
one, and let H_i^end be the original physical receiving height. On the
same bridge filtration define

    U_i(s)=E[H_i^end | F_s],     g_i(s)=F(U_i(s)).

A constant affine normalization of H can be included inside F. Conditional
Jensen gives g_i(s)<=E[F(H_i^end)|F_s]. For every nonnegative test of the
intermediate observation, first condition on the independent Gaussian
and then on F_s to obtain the positive measure domination

    E[g_i(s) K_s(y;W_s)]
       <=E[F(H_i^end) K_s(y;W_s)].                     (RSC12)

The measure on the right is the original endpoint feature weighted by
the actual attached bridge. Its conditional endpoint bridge satisfies
RSC6--11. Neither the feature nor the receiver has been frozen at the
incoming position. The argument also works with any finite common
incoming carrier and with the actual nontrivial bridge germ.

Split the right side by true sender/receiver core events before applying
RSC11. For good endpoint measures of masses M_i, a binary classifier and
output Cauchy--Schwarz give

    int sqrt(n_0^good n_1^good)
       <=C_d sqrt(M_0 M_1)
          exp[-c_d delta_x^2/((b+C_*)D_q)].              (RSC13)

As in MSG34, this is a conditional fixed-clock estimate before stable
clock averaging. The omitted endpoint populations enter through the
literal positive-tail Hellinger decomposition. A fixed small omitted
mass cannot be silently integrated against dr/r down to zero.

Finally SDR7 at s=1 gives, uniformly in the original sender row,

    P(|v_post|<=V_* | incoming,Q)
       <=C min(1,V_*^d Q^(-d/2)).                       (RSC14)

This follows from the Gaussian-tilted endpoint density upper bound and
volume of the receiver ball; it does not require a bound on v_pre.
For bounded incoming mass and F<=1, the same factor bounds the good
receiver feature mass. It may therefore be kept in the original
Q,eta Palm integral before reducing to q=Q-eta. The separate MSG34
receiver-core refinement performs that scalar integration.

## RSC5. Scope and next obligation

RSC4--14 rigorously remove the unbounded *intermediate* Stein velocity
from an endpoint-core classifier and give a true endpoint-mass gain.
They do not turn velocity-separated native colour cohorts into
spatially separated cohorts. That still needs receiving-height/source
purification on the same carrier. Nor do they prove a lower conditional
transition density for the endpoint given the entire bridge past;
RSC5 is an upper conditional concentration bound in the reverse
conditioning direction, obtained from exact reversibility.
