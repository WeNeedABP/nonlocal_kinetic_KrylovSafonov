# Rational-height finite-mark completion and the exact plateau defect

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **RPD35**. Status: proved scalar and same-observer current
identities; independent audit requested. No kinetic communication
theorem or terminal fine-face estimate is asserted.

## 1. Scope and ancestry

The matrix log-convex completion and its height-decay obstruction are
already in LX,
`../../2026-11-20-duality-regularisation/notes/challenge_logconvex_exponential_power_height.md`,
exact `05849fb276f73f7753f3a000b67ddba486132df4`, read in full in this
window. Pure exponential completion and its vanishing opposing-color
reserve are treated by EXR35,
`challenge_exponential_height_opposing_gradient_reserve.md`,
exact `547b431c2e541c222dadbe87460b2e7190e91e4c`, and EPC35,
`contact_exponential_completion_with_paired_curvature_reserve.md`,
current exact `62b0f49a7d621f6c74ed8ab27e0ccf72f307689a`.

The new calculation here keeps the entire receiving mark, proves a
finite-mark rational dual BEFORE observation, transports it through the
same positive observation, and computes the effect of an ACTUAL upper
cap. In particular a formal unbounded negative plateau tail is not a
legal conclusion when every height receiver remains at most H.

Use a nonnegative classical height f and

    g=eta(f)=(1+beta f)^(-k),   beta>0, k>0,
    theta=1/(k+1),   z=1+beta f,   a_f=k beta/z.      (R1)

For a positive ordinary source test phi, let
u=phi'/phi and r=(1+beta f')/(1+beta f)>0. The source-completed
one-mark expression, divided by g phi, is

       u r^(-k)-1+k(r-1).                           (R2)

Indeed -eta'(f)=a_f g and a_f(f'-f)=k(r-1).
All identities first apply to one mark or an even finite annulus.
They do not discard an outer receiver.

## 2. Exact untruncated rational dual

For every u>0,r>0,

    u r^(-k)-1+k(r-1)
                 >=[u^theta-1]/theta,              (R3)

with equality exactly at r=u^theta. Differentiation gives the unique
minimum: the derivative is k[1-u r^(-k-1)] and the second derivative
is positive. Thus R3 is an exact global minimization, not a local
Taylor estimate.

For a source inequality

    A f+delta J_f<=C,     A=Y+L_q,

one has the full product identity

    A(g phi)
      =g Yphi+phi Yg+int(g'phi'-g phi)q nu.

Substitute Yg=-a_f g Yf and the height source inequality. The resulting
lower bound is

    A(g phi) >=g Yphi-a_f C g phi
        +delta a_f g phi J_f
        +int g phi [u r^(-k)-1+k(r-1)]q nu.          (R4)

Here the product A(g phi) is tested against the actual conservative
source law; no transformed Markov row is introduced. By R3 its jump
term is at least

       (g phi/theta) int[(phi'/phi)^theta-1]q nu.     (R5)

The source loss satisfies a_f<=k beta. The last retained term in R4
is the original paired-height curvature reserve. The effective row
q g'/g is neither declared even nor uniformly bounded.

For a paired mark, the pure rational current R5 has a genuine positive
convex remainder:

    [e^(theta s)-1]/theta=s+psi(theta s)/theta,
    psi(s)=e^s-1-s>=0.                              (R6)

It reduces to the logarithmic exponential completion as theta tends
to zero. Its local quadratic reserve is proportional to theta.

## 3. Passage through the actual positive observation

Let K be any positive translation-invariant probability kernel for
which the following integrals are finite. Gaussian observations are
the intended application. Keep the actual source measure mu and its
actual row q(w), and define

    P=K(g mu),       N=K(q(w)g mu),
    phi=K^*T,       T>0.

For a receiving displacement h, Holder's inequality gives, separately
at every original source,

    phi(z)^(1-theta) phi(z+h)^theta
       >= K^*[T(.)^(1-theta)T(.+h)^theta](z).        (R7)

Multiplication by q(w)g(z)mu(dz) preserves this inequality. Therefore

    int qg phi[(phi'/phi)^theta-1]/theta dmu
       >=(1/theta)int N T[(T(.+h)/T)^theta-1].      (R8)

The SAME observation and source-indexed q occur on both sides.
There is no posterior row refit.

For the three-slot entropy of IBC35,

    R=P_*^(1-2p)P_0^p P_1^p,  T_i=p R/P_i,
    z_i=log[R(.+h)/R]-log[P_i(.+h)/P_i],

R8 is precisely

       (p/theta)int R A_i[exp(theta z_i)-1],
       A_i=K(q g_i mu)/P_i.                         (R9)

The base slot keeps its ordinary exponent-one current. On pairing,
the linear term is the same as in IBC; only the positive remainder
changes to

    D_i^theta=(1/theta)int R
                     [psi(theta z_i)+psi(theta z_i^-)].

The exact reversed-shift identity gives
C_i=int R(1-m)z_i, m=R(.+h)/R. Applying the scalar IBC inequality to
theta z_i proves

    |C_i|<=epsilon D_i^theta
                         +4 K_h/(epsilon theta),   (R10)

for 0<epsilon<=1. Thus the coefficient error has an explicit
theta-dependent constant and remains an ordinary finite-mark current.
A separate finite Fisher bridge is being written by
`/root/original_communication`; R3--10 do not rely on that pending
statement.

## 4. The exact upper cap prevents a false tail loss

Now retain the ACTUAL receiver restriction 0<=f'<=H and put

    Z=1+beta H,  t=Z/z>=1,
    ell=Z^(-k),  ell/g=t^(-k),
    w=g-ell>=0.                                    (R11)

The normalized zero-face color is w/(1-ell); the harmless common
normalization is omitted below. Source completion for this color
has the one-mark expression

    g phi { u[r^(-k)-t^(-k)]-(1-t^(-k))+k(r-1) }.   (R12)

The legal receiver ratio belongs to [1/z,t]. Relaxing only its lower
endpoint to zero gives a VALID lower bound with explicit value:

    R12 >=g phi F_t(u),

    F_t(u)=
      [u^theta-1]/theta-t^(-k)(u-1),
                       if 0<u<=t^(k+1);
      k(t-1)-(1-t^(-k)),
                       if u>=t^(k+1).             (R13)

The minimizer is min(u^theta,t). The two formulas and their first
derivatives agree at the joining point. The second branch is
nonnegative by the tangent inequality t^(-k)>=1-k(t-1).

If the lower receiver bound is also retained, the exact minimizer is

             r_*=max(1/z,min(u^theta,t)),           (R14)

inserted in R12. Consequently R13 remains valid without any condition
on the lower endpoint, and becomes exact when r_* is not below 1/z.

It is INCORRECT to continue the first branch to arbitrarily large u
and infer an unbounded negative term -ell*u. For large u the legal
upper cap forces f'=H, the receiving color is exactly zero, and the
correct minimum is the nonnegative constant in R13.

At an inactive source f=H, the actual field w has its global minimum
zero. Its material derivative is zero at interior time, and its
complete receiving contribution is

                     int w' phi' q nu>=0.          (R15)

This stronger sign should be kept directly rather than replaced by
an unconstrained feature dual.

The adverse scalar source after this subtraction is still
-a_f C g phi, with g rather than w. It is not bounded by a fixed
multiple of w phi near the plateau. Its Euler-weighted payment is a
separate obligation; unlike FPC's flat power, no such payment has been
proved here.

## 5. Where the rational reserve is lost near the plateau

At an active source t>1, the unconstrained branch is valid in a
neighborhood of u=1. It satisfies

    F_t(1)=0,  F_t'(1)=1-t^(-k),
    F_t''(1)=-(1-theta).                           (R16)

For an opposing logarithmic test pair u_+=exp(s),u_-=exp(-s),

    [F_t(exp(s))+F_t(exp(-s))]/2
        = [theta-t^(-k)]s^2/2+O_(t,k)(s^4).         (R17)

Thus the untruncated positive log-convex reserve survives after
subtracting the plateau precisely when ell/g=t^(-k)<theta. It is
negative in this local opposing direction when ell/g>theta.
This concerns a scalar completed current; it is not a counterexample
to a global native source estimate.

The DCC paired-curvature reserve does not repair R17 merely by being
added to the same pointwise minimization. To see the precise reason,
for sufficiently small s choose the legal receiving ratios

    r_+=exp(theta s)/cosh(theta s),
    r_-=exp(-theta s)/cosh(theta s).                (R18)

Their sum is exactly two. For every fixed interior source 0<f<H,
both stay in [1/z,t] when s is small enough. Thus the original paired
height increment is exactly zero and so is delta J's contribution
for this pair. The completed pair value is

    g phi {cosh(theta s)^(1/theta)-1
                               -t^(-k)[cosh(s)-1]}
       =g phi [theta-t^(-k)]s^2/2+O(s^4).          (R19)

Here the test is chosen with equal sender phi and paired ratios
exp(+s),exp(-s). This is a direct legal local-jet test, including the
upper cap and the paired curvature term. It shows only that this
particular scalar argument has no uniform positive plateau reserve.
No global complementary native pair is constructed by R18.

The height level where a fixed half-reserve is retained is

    ell/g<=theta/2
      iff 1+beta f<=(theta/2)^(1/k)(1+beta H).       (R20)

At large H this excludes a fixed k-dependent top fraction of the
height range. PGC35 gives an O(1/H) occupation bound for that gray
region on the actual pooled base. Its unweighted occupation bound is
not yet an Euler-weighted version of R17.

## 6. Native use and the exact remaining obligation

PGC35,
`contact_pooled_cap_gray_height_and_all_exponential_sources.md`,
exact `d51f6af0382a6a33828fdc439d07c9addbe04fd8`,
pays both caps' unscaled curvature and material action on one
conservative DCC calendar law. Hence the receiver and source
hypotheses used above are available at every fixed classical stage.

For the untruncated rational feature, R3 and R8 provide an honest
finite-mark analogue of the previously known log-convex matrix
completion. For the zero-face feature, R13 eliminates a false large
Euler-ratio divergence, but R17--19 locate a real loss of the local
opposing-color reserve near the plateau.

A closure must pay the adverse scalar Euler source a_f C g phi
near w=0 and control the top-height Euler-weighted current, or use
an entropy in which these contributions cancel with actual terms. Merely
multiplying its unweighted gray occupation by a uniform constant,
or treating the weighted color as a bounded-row Markov law, does not
supply that step. The original sharp problem remains unresolved.

