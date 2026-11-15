# Compact-parent polynomial fine approximation and the exact native tail gate

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **CPF**, version 1.
Status: elementary auxiliary theorem and an explicit conditional native
interface. The native population is NOT known to meet its tail premise.
In particular, the growing CPB stopping boxes do not supply compact
support for this theorem uniformly in the native classical index.

The global polynomial predictor restriction in JBP need not lose the
fine classifier when the actual parent position lies in one fixed
compact box. This fact follows from positive Bernstein polynomials,
not from density of polynomials in an arbitrary weighted L2 space.
The full unbounded Gaussian and physical-velocity tails are retained.
For the real native population, the same proof identifies the exact
additional polynomial tail loss that must be paid.

## 1. Exact experiment and inputs

Use JBP, `../../2026-11-13-continuation/notes/
joint_ballistic_polynomial_no_transport_reduction.md`, blob
`8435117a14ed78899841d99957ccb64c3d01d5e1`, and LFB version 2,
`../../2026-11-10-transport/notes/
integrated_logarithmic_fine_budget_and_critical_clock.md`, blob
`c70dd6a3dca90da8b3718f11048982872a779bbe`. Both exact sources were read
in full before this argument. JBP's unrelated auxiliary velocity Y
remains present; the predictors constructed here simply do not use D.

Choose the permitted JBP ground exponent beta=3/4, and set

    g(v)=exp(-<v>^beta),   h(f)=exp(-<f>^beta),
    F=X+tau V+epsilon Z,   D=V-Y,   tau=exp(-z),
    dN=a_0^(-1)g(V)h(F)dM_t dLaw(Y)dGamma(Z).

Here Z is the same independent standard Gaussian, epsilon is fixed
on every characteristic, and epsilon<=tau at the fine face. The
actual immutable bit is I. Assume M_t(1)<=M_0. We keep the full
original physical law; no compactification or stopping is made in
this definition.

Let theta=theta_alpha(t,.) be the original spatial decoder. At the
fine scale z, its two sets

    A_0={theta<=b alpha z},
    A_1={theta>=1-b alpha z}

have separation at least c exp(-z/4), for z in the fixed LFB range
z_0<=z<=c_*/alpha. The constants b,c>0 are structural. The actual
linear fidelity is

    integral_t integral g(V)|theta_alpha(t,X)-I| dM_t dt
                                                        <=C alpha+o_j(1).
                                                               (CPF1)

The subexponential g is bounded above by a fixed multiple of the
original Student endpoint ground, so this is the same fidelity
interface used in JBP, not a new field estimate.

## 2. A bounded Lipschitz version of the native classifier

If A_0 and A_1 are nonempty, put

    b_z(x)=dist(x,A_0)/(dist(x,A_0)+dist(x,A_1)).

Its denominator is at least dist(A_0,A_1). Consequently

    0<=b_z<=1,   Lip(b_z)<=C exp(z/4),
    |I-b_z(X)|^2<=1_{|theta(t,X)-I|>b alpha z}.       (CPF2)

For example, the Lipschitz claim follows by varying the two distance
coordinates separately: their partial derivatives in the displayed
ratio are bounded by the inverse sum. Both distance functions are
1-Lipschitz. If just A_i is empty, use the constant classifier of the
other color. If both are empty, use 1/2. The last inequality still
holds. All these choices are Borel at each fixed time and scale.

Since sup_v g(v)|v|^2 is finite, the actual law needs no unweighted
second velocity moment to give

    E_M,Gamma g(V)|F-X|^2<=C M_0(tau^2+epsilon^2).

Thus the bounded classifier itself satisfies

    E_N|I-b_z(F)|^2
      <=C integral g(V)1_{|theta(t,X)-I|>b alpha z}dM_t
          +C exp(-3z/2),                              (CPF3)

where a_0 and M_0 are absorbed into fixed constants. The positive
weight h<=1 may be discarded for this upper bound. Correlation of
X,V,I causes no issue; only Z is independent.

## 3. Explicit polynomial approximation on one fixed cube

Fix R_0>=1 and put R=R_0+2. For an integer n>=1 let p_n be the
tensor Bernstein polynomial of b_z on [-R,R]^d. Explicitly, with
t_j=(f_j+R)/(2R),

    p_n(f)=sum_{k_1,...,k_d=0}^n
       b_z(-R+2R k/n)
       product_j binom(n,k_j)t_j^(k_j)(1-t_j)^(n-k_j).

Its total degree is at most dn. On the cube its weights form a
probability distribution. If K_j are independent Binomial(n,t_j),
then p_n(f)=E b_z(-R+2R K/n); therefore Cauchy--Schwarz gives

    0<=p_n<=1 on [-R,R]^d,
    sup_cube |p_n-b_z|<=R sqrt(d/n) Lip(b_z).          (CPF4)

This proves the approximation estimate directly, without a polynomial
density or a Jackson theorem. Outside the cube, summing absolute
Bernstein weights gives the exact useful growth bound

    |p_n(f)|<=product_j (|t_j|+|1-t_j|)^n
             =product_j max(1,|f_j|/R)^n
             <=max(1,|f|_infinity/R)^(dn).           (CPF5)

Choose

    n_z=ceil(exp(5z/8)),   N_z=d n_z.

Then CPF4 implies

    sup_cube |p_(n_z)-b_z|^2<=C_R exp(-z/8).          (CPF6)

The degree is a deterministic function of z and the fixed dimension;
it does not depend on an individual classical derivative norm. The
polynomial coefficients may use the current decoder, as a candidate
in the actual least-squares infimum is allowed to do.

## 4. Complete fine-noise tail estimate for compact parents

Assume first |X|_infinity<=R_0. Write

    a=tau |V|_infinity,   b'=epsilon |Z|_infinity,
    K=2d n_z.

By CPF5,

    |p_(n_z)(F)|^2<=(1+a+b')^K
                          <=(1+a)^K(1+b')^K.          (CPF7)

If F is outside [-R,R]^d, then a+b'>=2, so either a>=1 or b'>=1.
For beta=3/4 there is a finite C_beta such that

    log(1+a)<=C_beta a^beta,   a>=0.

Because K=O(exp(5z/8)) whereas tau^(-beta)=exp(3z/4), at every
z>=z_1(d) we have K C_beta<=tau^(-beta)/2. Hence

    g(V)(1+a)^K<=exp(-a^beta/(2tau^beta))<=1,          (CPF8)

and on a>=1 it is at most exp(-1/(2tau^beta)). Also K epsilon<=1
for sufficiently large z, since epsilon<=tau and 5/8<1. The Gaussian
exponential moment therefore gives

    E_Gamma(1+b')^K<=E exp(K epsilon |Z|)<=C_d.

On b'>=1, we have |Z|>=epsilon^(-1). For large z,
K epsilon^2<=1/4, so

    K epsilon |Z|<=|Z|^2/4 on this event.

Integrating against the full Gaussian density gives

    E_Gamma[(1+b')^K 1_{b'>=1}]
                                  <=C_d exp(-c_d/epsilon^2).

Combining both events in CPF7--8 proves

    E_M,Gamma g(V)(1+|p_(n_z)(F)|^2)
          1_{|F|_infinity>R, |X|_infinity<=R_0}
                       <=C M_0 exp(-c tau^(-beta)).    (CPF9)

The possible zero value epsilon=0 is obtained by deletion of the
Gaussian-tail event. For the actual experiment epsilon>0. No velocity
tail or Gaussian tail has been conditioned away. The bound is uniform
over the full parent law, subject only to its mass bound and the
displayed restriction on X.

## 5. Compact-parent fine theorem and degree selection

Let E_N(T,tau) be JBP's actual GLOBAL least-squares risk among all
joint polynomials in (F,D) of total degree at most N. The polynomial
p_(n_z)(F) is an admissible candidate. Combining CPF3, CPF6 and CPF9
shows, if M_t is supported on |X|_infinity<=R_0, that

    E_(N_z)(T,exp(-z))
       <=C integral g(V)1_{|theta(t,X)-I|>b alpha z}dM_t
          +C_R exp(-z/8).                            (CPF10)

The estimate holds for z>=max(z_0,z_1), epsilon<=exp(-z), and
z<=c_*/alpha. The Gaussian epsilon may be fixed below the lowest
floor of the whole finite prefix, exactly as in JBP.

After integration in the true horizon T, the same t=T-exp(-z)
change of variables as LFB places all physical times in one fixed
strip. Tonelli and the layer cake in CPF1 yield, for every fixed
finite M in the fine range,

    integral_(z_*)^M integral_T E_(N_z)(T,exp(-z)) dT dz
                                                  <=C_R+o_native(1).
                                                               (CPF11)

If a compact-parent population also satisfies all the exact JBP
source/current premises with a structural positive source floor,
then JBP16 gives a fixed positive lower bound for the horizon
integral of E_N at EVERY degree and fine floor. Its constants are
independent of N. It is legitimate to apply that bound separately
with N=N_z at each fixed floor and then integrate in z. No current
is differentiated through the changing degree N_z, and there is no
degree-enlargement face. CPF11 would contradict this lower bound
for a sufficiently large finite M, followed by the native limit.

This conditional implication does not assert that the actual native
population has compact parent positions.

## 6. Exact tail interface for the real population

For an unrestricted actual M_t define the nonnegative full tail loss

    T_(R_0,n)(T,tau)
      =a_0^(-1) E_M,Y,Z g(V)h(F)
          [1+max(1,|F|_infinity/R)^(2dn)]
          1_{|X|_infinity>R_0},
    R=R_0+2.                                         (CPF12)

It is finite at every finite n: h absorbs every polynomial in F,
while g<=1 and M has bounded mass. This uses no X moment. The
entire proof above, restricted to the good parent event, gives

    E_(N_z)(T,exp(-z))
       <=C integral g(V)1_{|theta(t,X)-I|>b alpha z}dM_t
          +C_R exp(-z/8)+2T_(R_0,n_z)(T,exp(-z)).     (CPF13)

Consequently an actual native estimate

    sup_(fixed finite M) limsup_native
       integral_(z_*)^M integral_T
          T_(R_0,n_z)(T,exp(-z)) dT dz <infinity       (CPF14)

with ONE fixed structural R_0, or a suitably quantified replacement
that preserves all constants and prefix limits, would transfer the
constant polynomial fine budget and close this JBP route. Even a
single-floor version small compared with the exact JBP source floor
would be useful. CPF14 is not proved here.

In particular an unweighted tail probability is not CPF12. Its
crude bound is

    T_(R_0,n)<=C_(R_0,n) M_t{|X|_infinity>R_0},
    C_(R_0,n)=a_0^(-1) sup_f h(f)
                       [1+max(1,|f|_infinity/R)^(2dn)].

Although finite, log C_(R_0,n) can grow on the order of n log n.
Indeed the maximum of r^(2dn)exp(-r^beta) occurs at
r^beta=2dn/beta. A polynomial position-moment bound or ordinary
tightness does not give the uniform loss estimate CPF14 by this
inequality. No such replacement has been made.

## 7. Native box audit and the actual remaining action

Root checked the exact CPB source
`../../2026-11-09-signed-current/notes/
classical_prelimit_common_folded_transport_bridge.md` while this
lemma was being derived. CPB's stopping radius is R_j tending to
infinity; the compact support of the classical W_j is individual
in j. Its exit estimate is of the form

    P(tau_j<=T)<=C_T R_j^(-p),

for a fixed positive p, and tau_j exits the growing phase box.
This does not say that |X| lies in ONE structural compact box
apart from an error tending to zero. A Bernstein degree or constant
depending on R_j cannot be inserted in CPF11 without a new diagonal
estimate. The source positions being compact at birth likewise do
not compactly support their full old-source continuations.

Thus the exact new result is CPF10--13. The next executable
mathematical action is to pay CPF12 using actual same-law information
about the COLOR LOSS in the far spatial region, or to produce a
different approximation with a demonstrated native tail bound.
Ordinary mass tails, source compactness, and a growing classical
box are not that estimate. The target remains unresolved.

Provenance: the compact-parent Bernstein construction and tail proof
were derived by /root/lag_flux. Root independently checked the
critical native box issue and prevented the compact-parent premise
from being mistaken for an established native fact.
