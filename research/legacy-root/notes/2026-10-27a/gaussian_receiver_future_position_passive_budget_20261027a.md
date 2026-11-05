# A full passive budget for Gaussian receiver fibres and future-position observations

Date: 2026-10-27. Author: `/root/physical_winners`.
Status: complete auxiliary candidate; independent reconstruction requested.
This is a FROZEN receiver-product experiment. It permits an arbitrary
singular spatial prior and arbitrary Borel spatial colors, but requires a
fresh independent Gaussian velocity. It does not assume that actual evolved
phase laws retain this product form.

The new observation records future POSITION only. It neither reveals a
subordinator nor includes terminal velocity. The proof uses the exact paired
current identity from SCP/UCP and elementary Gaussian score estimates.

## GFP1. Precise experiment and all-order conclusion

Fix d>=1, 0<sigma<2 and p=1+sigma. Let X have any probability law supported
in a spatial ball of radius B>0. Let `V~N(0,tau I_d)`, tau>0, independently
of X, and let `F=F(X)` take values in [0,1], with no continuity assumption.
Put `V_F=Var(F)`. A fixed positive constant c_0 specifies the copied noise:
for each h>0, let C_h be independent isotropic stable noise with exponent

    E exp(i xi.C_h)=exp(-c_0 h^(1+sigma)|xi|^sigma).

Observe

    O_h=X+h V+C_h.

At Gaussian current size q and direction theta, apply the original hidden-
state-dependent even mark j=theta T_(q,X,V,theta)(B_q), retaining the old
posterior m_h and the pre-jump color. The maps have fixed odd bi-Lipschitz
bounds as in SCP4; they may otherwise depend arbitrarily on (X,V), q and
theta. Define

    T_(q,theta)(h)=E[2F{m_h(O_h+h j)-m_h(O_h)}
                        -{m_h(O_h+h j)^2-m_h(O_h)^2}].

Use the same stable current clock and spherical normalization as SCP.
Then the ENTIRE absolute passive budget

    J=int_0^infinity dh int nu(dq)dtheta |T_(q,theta)(h)|

is finite, uniformly over the spatial prior, the color and the allowed
state-dependent maps. With the dimensionless quantity

    R=B/tau^((1+sigma)/2),

one has

    J<=C R^(sigma/(2sigma+1))                      if 0<R<=1,
    J<=C [1+R^(sigma/(1+sigma))]                   if R>=1.   (GFP1.1)

Constants depend only on d,sigma,c_0 and the fixed mark bounds. In particular
J tends uniformly to zero for fixed B when tau tends to infinity. All q and
h, both signs of the current, and all velocity tails are retained. The result
holds also for sigma<=1; no first moment of the stable current is used.

A direct physical-current version holds for any nonnegative even multiplier
bounded above by a structural stable density, with the absolute value taken
after its velocity-increment integral. The Gaussian-channel formulation is
stronger about where the absolute value is placed.

If a latent binary initial branch I is independent of V conditional on X,
and the current kernel depends only on the actual state (X,V), then the same
current is obtained by replacing I with `F(X)=E[I|X]`. Both the linear color
term and the quadratic posterior depend only on that conditional mean.
Thus no single-valued branch label at an overlapping spatial point is needed
for the frozen theorem. The shared physical kernel is essential to this
particular latent-label replacement.

## GFP2. Normalize the observation and retain the Gaussian fibre

Divide the output by h. The posterior information and first variation are
unchanged by this invertible output transformation. Write

    Y=X/h+V+S_h,       S_h=C_h/h,
    E exp(i xi.S_h)=exp(-c_0 h |xi|^sigma).

The mark now changes Y by j. Let m denote its pre-posterior. At each fixed
h, `(Q,F)=(X/h+S_h,F(X))` is an arbitrary joint hidden pair, independent of
the Gaussian V. Therefore m is a Gaussian-channel posterior for the bounded
label F. This is true even though the current mark depends on V; that
dependence will be retained until it is bounded by the original envelope.

## GFP3. Weighted Gaussian derivatives of an arbitrary posterior

The following estimates hold for ANY joint pair (Q,F), 0<=F<=1, independent
of V~N(0,tau I). Let Y=Q+V, p its density and m=E[F|Y]. Put

    s(V)=-V/tau,
    H_ij(V)=V_i V_j/tau^2-delta_ij/tau.

Differentiating the Gaussian convolution quotient gives

    partial_i m=E[(F-m)s_i(V)|Y],
    partial_ij m=E[(F-m)H_ij(V)|Y]
                     -partial_i m E[s_j(V)|Y]
                     -partial_j m E[s_i(V)|Y].            (GFP3.1)

Conditional Jensen, Hölder and Gaussian moments imply

    int p |grad m|^4<=C tau^(-2),
    int p |D^2m|^2<=C tau^(-2).                         (GFP3.2)

For example each gradient has every L^r(p) norm bounded by C_r tau^(-1/2).
For the product terms in the Hessian use their L^4 norms, and for H_ij use
its Gaussian second moment. These are probability-weighted estimates;
no pointwise Gaussian likelihood ratio or density bound for Q is assumed.

For the fixed true label F define `psi_F(z)=2F m(z)-m(z)^2`. Its output
Hessian satisfies

    |D^2 psi_F|<=2|D^2m|+2|grad m|^2.

Consequently its L^2 norm under the original JOINT (Q,F,V) experiment is
at most C/tau. If Y is shifted by a deterministic j while F is kept, change
only the Gaussian variable V. Its shifted density has a likelihood ratio
whose L^2 norm is `exp(|j|^2/(2tau))`. Cauchy--Schwarz therefore gives

    E |D^2 psi_F(Y+j)|<=C tau^(-1) exp(|j|^2/(2tau)).       (GFP3.3)

No change of the hidden pair or of its label was made in this step.

## GFP4. Every fine horizon has a uniform absolute current bound

The actual current density at hidden (X,V) is even. Center its first
variation before taking an absolute value. The original Gaussian envelope
then gives, channel by channel,

    |T_(q,theta)(h)|
       <=(1/2) int g_q(j) E|psi_F(Y+j)+psi_F(Y-j)-2psi_F(Y)|dj.

The mark-dependent coefficient was replaced only by an UPPER bound;
there is no assertion that it becomes independent of V in the original law.
The second-difference integral formula and GFP3.3 give, for |j|<=sqrt(tau),

    E|psi_F(Y+j)+psi_F(Y-j)-2psi_F(Y)|<=C |j|^2/tau.

For larger j, boundedness of F,m gives a uniform constant instead. Integrate
all q and directions using the stable Gaussian-envelope identity. The two
radial integrals on |j|<=sqrt(tau) and its complement are finite because
0<sigma<2. Their sum is

    B(h):=int nu(dq)dtheta |T_(q,theta)(h)|
                                      <=C tau^(-sigma/2)  (GFP4.1)

for EVERY h>0. This is the decisive difference from a fixed-velocity atom:
the Gaussian receiver width prevents a microscopic-horizon divergence.

## GFP5. Coarse horizons: compact spatial support supplies an integrable tail

Let l_h be the density of S_h, with stable scale r_h=h^(1/sigma). Its
relative derivative bounds are

    |D^j l_h|<=C_j r_h^(-j) l_h,       j=1,2.

These can be proved by the same elementary large/small jump split as SCP2:
the small-jump density and its derivatives are Schwartz; the compound-Poisson
large-jump density has the stable polynomial tail; one and two large jumps
give the matching positive lower bound. Scaling gives the displayed forms.
Convolution with the independent Gaussian preserves them. Thus the effective
noise density `kappa_h=l_h*phi_tau` has the same bounds, irrespective of tau.

In the normalized observation Y, the hidden spatial shift is X/h. After a
translation put |X|<=B. If

    h>=h_B=C B^(sigma/(1+sigma)),

with the fixed C sufficiently large, every such shift is at most a small
fixed multiple of r_h. Integrating the logarithmic gradient gives a uniform
local likelihood comparison. In the centered posterior numerator subtract
the likelihood at the origin; its constant part cancels because
`E(F-EF)=0`. The relative first and second derivatives then imply

    ||m-EF||_infinity<=C B sqrt(V_F)/(h r_h),
    ||grad m||_infinity<=C B sqrt(V_F)/(h r_h^2).          (GFP5.1)

The same subtraction after one differentiation proves the second estimate;
the denominator remains between fixed multiples of the origin likelihood.
In particular the copied posterior information tends to zero at infinity.

For the stable velocity-increment energy

    D(h)=int p(y) int |m(y+j)-m(y)|^2|j|^(-d-sigma)dj dy,

a split at |j|=r_h gives

    D(h)<=C B^2 V_F h^(-3-2/sigma).                     (GFP5.2)

The paired current estimate is applied using the ORIGINAL stable noise
l_h conditional on hidden (X,V), not by falsely making the current
independent of V. Its bounded logarithmic gradient yields
`I(h)<=C/h`, while its posterior risk is at most V_F. The SCP/UCP absolute
pairing and channel Cauchy--Schwarz therefore give

    B(h)<=C[D(h)+sqrt(V_F D(h)/h)]
          <=C B V_F h^(-2-1/sigma),       h>=h_B.         (GFP5.3)

The last simplification uses the defining lower bound on h. This pays the
entire coarse horizon range, including arbitrarily large current marks.

## GFP6. Integrate and check the parameter scaling

Put `a_0=C tau^(-sigma/2)` and `b_0=C B`, using V_F<=1/4. Equations GFP4.1
and GFP5.3 imply

    J<=a_0 h_B+int_(h_B)^infinity min(a_0,b_0 h^(-beta))dh,
    beta=2+1/sigma>1.

The integral over (0,infinity) of the latter minimum is at most
`C b_0^(1/beta) a_0^(1-1/beta)`. Hence

    J<=C [R^(sigma/(1+sigma))+R^(sigma/(2sigma+1))].       (GFP6.1)

For R<=1 the first power is at most the second, proving GFP1.1 there.
For R>=1 use instead the coarse integral alone, which is bounded by a
constant times V_F, and the fine term `a_0 h_B`. This gives the second
line of GFP1.1. All powers have the correct kinetic scaling: dilating
X by r^(1+sigma), V by r and h by r^sigma leaves R invariant and leaves
the stable current/horizon measure unchanged.

## GFP7. Scope relevant to the continuing investigation

The theorem applies at a fresh receiving-time product law
`mu_X tensor Gaussian_tau`, with a spatial label or its conditional mean.
It covers arbitrary spatial microstructure, including singular mu_X and
Borel colors. The full negative part is included, unlike a merely positive
current estimate. The wide-velocity smallness is a genuine quantitative
feature of this frozen experiment.

An actual state-dependent evolution usually destroys the independent
Gaussian velocity product. Applying GFP at later times without restoring
or proving that structure would be invalid. Likewise, replacing the live
solution color F(t,x,v) by a spatial receiver average requires its paid
error in the relevant current and evolution identity; small source-state
L2 error by itself is not such a payment. No claim is made here that a
free initial Gaussian variable remains usable as independent observation
noise after arbitrary adaptive evolution. The remaining target obligation
continues to concern the actual physical-time receiver/reveal balance.
