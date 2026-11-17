# Every-output conditional velocity bounds for the actual seeded recent source

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **RPO26**, version 2, frozen for independent audit.
Version 2 adds the compact-block covariance lower bound suggested and
independently reconstructed by /root/fourier_contrast. Version 1 is
preserved; its numbered formulas are unchanged.
Status: a pointwise refinement of inherited RMP, with its literal source
unchanged. No ordinary-parent moment floor or communication is proved.

The main difference from RMP is that there is NO exceptional output set.
A spatial Student tail and the exponentially small old-age mass give
uniform conditional bounds at EVERY output, separately for each color
and original birth fiber. The cost is an explicit relation between the
recent age scale h and the raw spatial noise epsilon, and the moment
range k<2sigma. The copy is RAW SPATIAL ONLY, not the tempered focal copy.

## 1. Exact native population and inherited moment input

Keep NLA/HVR's actual full natural law Q=q g(v+w)/g(v), with original
even stable multiplier q in [lambda,Lambda], g proportional to
<v>^(-d-sigma), and the true receiver eta proportional to g^2.
Keep the original first-product birth S and immutable bit I.

At each original fiber S, let mu_(i,S,c) be the ordinary actual law
at physical time S+c, of total mass M_i(S). The first position lies
in one fixed compact set, and its first velocity has the genuine
product receiver eta. All old histories are retained. Put

    B_(i,S,c)=mu_(i,S,c)^X tensor eta,
    nu_(h,i,S,c)=e^(-c/h)mu_(i,S,c)
       +int_0^c h^(-1)e^(-a/h)
                     (Q^g_(S+c-a,S+c))^*B_(i,S,c-a) da.    (RPO1)

The seed is included. This is the EXACT seeded recent population,
not a new process with physical reset rate h^(-1). Its color mass
is M_i(S), for every c,h. Use a fixed horizon 0<=c<=T.

NML v2 already proves the full product-start path moment range

    E^g sup_(0<=a<=T)<V_a>^p<=C_p,     p<d+2sigma.           (RPO2)

Its constants are uniform conditional on arbitrary birth position,
time and retained history. Integrating X'=V gives the corresponding
phase moments from the compact first position. For a later literal
product birth at x, the bound for the position factor is
C(1+|x|^p); the actual parent has that moment. Thus, for k,r>=0 with
k+r<d+2sigma, every actual product-source leg, the seed, and RPO1 obey

    int <x>^r <v>^k d(measure)<=C_(r,k) M_i(S).              (RPO3)

For a leg from B_s the constant is uniform in s and its elapsed age.
To see this directly, condition on its parent x, use
<X_a>^r<=C(<x>^r+|int_0^a V_l dl|^r), and use RPO2 at order r+k.
No moment is inferred by dividing an aggregate color error by a
small M_i(S). All estimates below are homogeneous in this original
mass; zero-color fibers contribute nothing.

## 2. Student output and two elementary bounds

Fix r>d and

    K_epsilon(z)=c_(d,r) epsilon^(-d)
                     <z/epsilon>^(-r),  0<epsilon<=e^(-1).
    Y=X+epsilon Z,       Z has density K_1.                 (RPO4)

Let m_i(S,y) be the output density of nu_(h,i,S,c). Uniformly,

    K_epsilon(y-x-z)/K_epsilon(y-x)
                                      <=C<z/epsilon>^r,
    |grad K_epsilon|<=C epsilon^(-1) K_epsilon.            (RPO5)

The first follows from <a><b> >=c<a+b>. Also,

    K_epsilon(y-x)<=C epsilon^(-d)<y>^(-r)<x>^r.            (RPO6)

A fixed compact contains at least half the spatial mass of EVERY
measure in RPO1, by RPO3 at any positive order. Restricting to that
compact gives the uniform lower bound

    m_i(S,y)>=c M_i(S) epsilon^(r-d)<y>^(-r).               (RPO7)

This is only a noisy-output floor, not an actual spatial density.
It holds for the seed and all ages, so there is no missing c=0 case.

If r+k<d+2sigma, RPO3 and RPO6 give for any source leg or seed

    int <v>^k K_epsilon(y-x) d(measure)
                      <=C M_i(S)epsilon^(-d)<y>^(-r).     (RPO8)

## 3. A young product leg, without conditioning its future

Start one actual full continuation at X_0=x, V_0~eta, retaining all
prebirth history. Write Z_a=X_a-x=int_0^a V_l dl. RPO2 gives

    E|Z_a|^p<=C_p a^p,       p<d+2sigma.

Choose a fixed small c_0>0 so that, for every a<=c_0 epsilon,

    P(|Z_a|<=epsilon)>=1/2.

This uses any fixed positive p; it needs no first moment. On that
event the reverse ratio in RPO5 is bounded below by a constant.
Consequently

    E K_epsilon(y-X_a)>=c K_epsilon(y-x).                 (RPO9)

For r+k<d+2sigma, the other direction of RPO5 and RPO2 give

    E[<V_a>^k K_epsilon(y-X_a)]
                <=C K_epsilon(y-x),   a<=c_0 epsilon.     (RPO10)

Indeed the expectation of <V_a>^k<Z_a/epsilon>^r is uniformly
bounded by the path moment of order k+r. Both bounds are conditional
on the INITIAL history only. The future jump path is averaged,
and the original full feedback is never frozen.

Integrate RPO9--10 against the literal birth measure at each source
time. Over any collection of ages a<=c_0 epsilon, the weighted
k-moment output is at most a constant times its OWN mass output.

## 4. Exponential old ages are retained and paid pointwise

For any a_0>0, the total recent-mixture weight of ages at least a_0
(including the seed if c>=a_0) is at most e^(-a_0/h). In fact for
c>=a_0 its value is exactly

    e^(-c/h)+int_(a_0)^c h^(-1)e^(-a/h)da=e^(-a_0/h).

Use RPO8 for this old-age numerator, and divide by the FULL output
floor RPO7. This gives

    old weighted moment / m_i
                          <=C epsilon^(-r)e^(-a_0/h).    (RPO11)

There is no unsupported claim that an exponentially small prior
remains small after output conditioning: RPO7 pays the amplification.

With a_0=c_0 epsilon, combine RPO10--11:

    BOX:
    E_(nu_h)[<V>^k|S,Y=y,I=i]
       <=C[1+epsilon^(-r) exp(-c_0 epsilon/h)],
       whenever r+k<d+2sigma.                            (RPO12)

Thus every fixed k<2sigma admits a choice d<r<d+2sigma-k.
For example the right side is uniformly bounded if

    h<=c_0 epsilon/[(r+1)log(1/epsilon)].

The mass M_i(S) cancels exactly. Constants do not depend on how rare
the color is on that original fiber or at that output. The same
constants apply before integrating S.

## 5. Bounded velocity features converge uniformly to their true receiver

Let beta be a fixed bounded C_b^2 vector feature. The full natural row
satisfies |L_Q beta|+Gamma_Q beta<=C_beta globally, by the original
even pairing, the relative Student derivatives and the complete
large-mark rate. Therefore, on each product-source leg,

    E|beta(V_a)-beta(V_0)|^2<=C_beta a.                    (RPO13)

Fix p with r<p<min(d+2sigma,2r), set alpha=1-r/p>0, and choose

    0<theta<min(1,p-r).

At a young age a<=c_0 epsilon, decompose

    E[K beta(V_a)]-(eta beta) E K
     =E[K(beta(V_a)-beta(V_0))]
        +E[(K-K_epsilon(y-x))(beta(V_0)-eta beta)].

Holder with conjugate exponents p/r and p/(p-r)>=2, bounded beta,
RPO13, and RPO5 pays the first term by
C K_epsilon(y-x) a^alpha. For the second use

    |K_epsilon(y-x-z)-K_epsilon(y-x)|
      <=C K_epsilon(y-x)|z/epsilon|^theta<z/epsilon>^r,

and RPO2 at order r+theta<p. It costs
C K_epsilon(y-x)(a/epsilon)^theta. Divide by RPO9:

    |E[beta(V_a)|Y, birth history]-eta beta|
                    <=C[a^alpha+(a/epsilon)^theta].     (RPO14)

The conditional notation means the noisy output of the actual averaged
future leg; no future-path conditioning is performed.

Choose any fixed b>0, let L=r+b, and put

    a_0=L h log(1/epsilon)<=c_0 epsilon,
    xi_beta=a_0^alpha+(a_0/epsilon)^theta+epsilon^b.        (RPO15)

On ages below a_0 use RPO14. On all older ages, including the seed,
bounded beta and RPO11 with k=0 give C epsilon^b. Hence

    BOX:
    |E_(nu_h)[beta(V)|S,Y,I=i]-eta beta|<=C xi_beta       (RPO16)

at EVERY output. Apply the same statement to beta tensor beta.
If Cov_eta(beta)>=c_beta Id, then for xi_beta sufficiently small,

    Cov_(nu_h)(beta(V)|S,Y,I=i)>=(c_beta/2)Id.            (RPO17)

The mixed-color covariance and the reversed-color squared-Brier-loss
covariance inherit this lower bound by the elementary variance
decomposition. More generally the same conclusion holds for the
Gram matrix of (1,beta). A concrete beta is v/<v>, whose eta
covariance is a fixed positive scalar matrix.

RPO16--17 work at EVERY stable order, using bounded features.
The smallness condition is h log(1/epsilon)/epsilon ->0 with the
displayed powers. The compact-block corollary below also yields an
unweighted covariance LOWER bound; closeness to the full receiver
covariance and uniform upper moments remain separate statements.

## 5a. Compact blocks give an unweighted covariance lower floor

This corollary was identified by /root/fourier_contrast during the
independent audit of v1. Fix a smooth compactly supported function
0<=chi<=1, positive on a nonempty open ball, and put psi(v)=(1,v).
The receiver matrix

    G_eta=int chi(v)psi(v) tensor psi(v) eta(v)dv

is strictly positive definite. Indeed a nonzero affine function
cannot vanish on that ball, and eta is strictly positive there.

Apply RPO16 jointly to the bounded smooth tests chi, chi v_j,
and chi v_jv_k. Their full natural generators and quadratic
variations are bounded; their compact support avoids any missing
unbounded moment. For xi_beta sufficiently small, at EVERY output
and every nonzero original color fiber,

    BOX:
    E[chi(V)psi(V) tensor psi(V)|S,Y,I=i]>=c_chi Id.        (RPO17a)

For arbitrary a,b in R^d, take the coefficient vector
(-a dot b,a). Since chi<=1,

    E[|a dot(V-b)|^2|S,Y,I=i]
      >=E[chi(V)|a dot(V-b)|^2|S,Y,I=i]
      >=c_chi[|a dot b|^2+|a|^2]>=c_chi|a|^2.            (RPO17b)

The inequality makes sense as an extended nonnegative integral
even if the unweighted second moment is infinite. If d+2sigma>2,
NML and boundedness of K_epsilon give a finite conditional second
moment at EVERY output with positive denominator. Taking b to
be its actual conditional mean then proves

    Cov(V|S,Y,I=i)>=c_chi Id.                            (RPO17c)

The mixed-color and reversed-color Brier-loss mixtures have the
same lower floor. No inverse-covariance exceptional set is needed
for this recent/noisy population. If a higher fixed dimension is
chosen using NML, its entire native construction must be rebuilt;
this is not a projection identification of two natural laws.

This lower floor is available at every sigma, with the declared
finite-second-moment qualification. The stronger sigma>3/2
condition in RPO19 is needed for UNIFORM CLOSENESS to C_eta,
not for RPO17c. A covariance upper bound is likewise a separate
claim.

The recent scale tends to zero faster than the spatial noise.
At fixed h>0 one cannot let epsilon->0 while retaining RPO15.
The limit of the recent population as h->0 is its product source;
this result does not force a floor for the unchanged ordinary
parent and does not contradict the inherited actual-row moment
obstructions.

## 6. Unbounded first and second moments: explicit order restrictions

Suppose r+2<d+2sigma, which is possible exactly when sigma>1.
The full bounds |L_Q V|<=C<V> and RPO2 justify Dynkin for
K_epsilon(y-X_a)V_a. Its transport integrand is bounded, relative
to K_epsilon(y-x), by C epsilon^(-1)<V>^2<Z/epsilon>^r;
the collision term uses the lower power. At birth eta V=0.
Thus for a<=c_0 epsilon,

    |E[K_epsilon(y-X_a)V_a]|
                         <=C(a/epsilon)K_epsilon(y-x).

For the cutoff a_0 in RPO15, the old first-moment numerator is paid
by RPO11 with k=1. Consequently

    BOX:
    |E_(nu_h)[V|S,Y,I=i]|
       <=C xi_1,
    xi_1=h log(1/epsilon)/epsilon+epsilon^b.              (RPO18)

The constant includes the fixed L=r+b. No symmetry of the natural
row is assumed; its true natural drift is included in L_QV.

If r+3<d+2sigma, possible exactly when sigma>3/2, the same argument
for V tensor V-C_eta uses the full bound
|L_Q(V tensor V)|<=C<V>^2 and the third transport moment. It gives

    |E_(nu_h)[V tensor V|S,Y,I=i]-C_eta|<=C xi_1.          (RPO19)

Together with RPO18 this yields an EVERY-output unweighted
conditional covariance floor near C_eta, if xi_1 is small. This
is a stronger pointwise conclusion than RMP's good-set estimate,
but has a stronger order/noise-tail requirement. The order
restriction must not be removed by citing unconditional moments:
the relative Student-output estimate spends r additional powers.

## 7. Linear-risk pressure and a linear-risk recent transport clock

For sigma>1 choose r+2<d+2sigma and the h,epsilon relation above.
Let u=P(I=1|S,Y), m=m_0+m_1 and vbar=E[V|S,Y].
The per-color second-moment bound RPO12 implies

    M_I=E[(I-u)^2|V-vbar|^2]<=C r_X(I),
    r_X(I)=int m u(1-u).                                (RPO20)

Indeed the two conditional color second moments are bounded by C,
as is |vbar|^2. Multiply their two bounds by
u(1-u)^2 and (1-u)u^2 and sum. Thus this is a genuine same-recent-law
linear pressure bound, not an interpolation from aggregate moments.

It also gives the corresponding linear pressure bound for a positive-
ridge regression on FIXED BOUNDED velocity features: the conditional
slope square is bounded by C_ridge u(1-u), and the remaining feature
difference is bounded. A fixed normalized regression risk controls
r_X from below as in BCV/NVR. No affine unbounded-V fourth pressure
bound follows from this argument.

For the same actual recent prior and a bounded live U, a global
p>2 velocity moment and E|U-I|=delta imply

    sqrt(M_U)<=sqrt(M_I)+C delta^((1-2/p)/2),
    M_U<=C r_X(U)+C delta^(1-2/p).                       (RPO21)

The first is the triangle inequality for the positive seminorm
sqrt(E[(F-E(F|Y))^2|V-vbar|^2]), followed by Holder and conditional
Jensen. The second also uses Hilbert projection contraction for
r_X. It uses the ACTUAL recent fidelity delta; seed and integrated
birth errors are retained when estimating it by native data.

For the immutable bit, physical velocity jumps do not change this
raw-X observation. Its reverse transport current is exactly

    T_h=2 int m Cov(I,V|S,Y) dot grad_y u.

One has Cov(I,V)=u(1-u)(vbar_1-vbar_0), while RPO5 gives
|grad u|<=C epsilon^(-1)u(1-u). RPO18 therefore proves

    BOX:
    |T_h|<=C [h log(1/epsilon)/epsilon^2
                                +epsilon^(b-1)] r_X(I). (RPO22)

Choose b>1 and h log(1/epsilon)<<epsilon^2 to make this a vanishing
LINEAR risk clock. RMP already gives the stronger-in-h additive
bound C h/epsilon^2 without an output floor; RPO22's distinct
feature is its factor r_X(I). It is not uniformly stronger in
every parameter comparison.

The heat identity for a Gaussian covariance parameter can also be
used with RPO20: add a Gaussian of covariance a Id with
0<=a<=C_0 epsilon^2. Its convolution kernel remains comparable to
K_epsilon and retains the same relative shift/score bounds uniformly.
Then |T_h|<=2 sqrt(C r_X partial_a r_X) for the immutable bit.
This does not assign a favorable sign to a chosen physical noise path.

## 8. The exact source is still the old-parent source

At the SAME spatial observation let R_i be the copied ordinary-parent
spatial color density, v=R_1/(R_0+R_1), and N_i=m_i for nu_h.
The exact reverse recent source is unchanged:

    S_h=[B(N)-B(R)-int R|u-v|^2]/h.                       (RPO23)

Here B denotes the quadratic binary perspective. The parent in R
is the actual ordinary mu, not nu_h. None of RPO12, RPO17, RPO19
or RPO22 is a statement about that parent's fine conditional
velocity moments or its flux.

RMP's full moment comparison still gives only an O(1/epsilon)
absolute source bound after division by h. The favorable pointwise
recent moments cannot erase that factor or replace RPO23 by a
self-source damping formula. A moving epsilon has its own derivative.
There is no claim that a vanishing recent transport clock forces
ordinary spatial communication.

## 9. Exact provenance and continuation point

- Inherited RMP v1:
  research/2026-11-13-continuation/notes/recent_product_moments_and_copied_pressure.md,
  blob b5a7e59c1b45c1d6a4823c1963eb80493646a8b4; independent audit
  audits/root_audit_recent_product_moments_and_pressure.md,
  blob 0b41cf1b47b9da047cb8c924ace833cd513132f1.
  Read completely. RMP already proves moment-valued copied TV,
  the seeded mixture, good-set pressure, additive transport and
  the exact unpaid source. Those are inherited.
- NML v2:
  research/2026-11-13-continuation/notes/sharper_natural_path_moments_and_fixed_dimension_lift.md,
  blob 4e3c82f3e99140dcb5623cce6f500514d923e758; audit
  860cc0e6c2ec920fe27f9508092543a28ddb3759. Read completely.
  Its full product-start path moments are the moment input here.
- BLC v2, notes/native_recent_brier_logarithmic_moment_condition.md,
  blob 9675387c07ba3257a62d1e6d53048a951022ab4a. Read completely.
  It already supplies pointwise copied bounded-Gram floors and
  logarithmic loss conditioning for the EXACT tempered focal copy,
  uniformly in h. RPO uses a DIFFERENT raw spatial Student copy,
  with h tied to epsilon; its constant Gram floor is not a
  substitution into BLC's observation.
- NLA/HVR retain the original first birth, actual full continuations
  and literal product source. BCV/NVR and HPG give the stated
  regression and heat conventions; none supplies RPO23's sign.

The scoped improvement is pointwise every-output recent conditioning
and its relative-risk consequences. The next action must control the
unchanged ordinary-parent source/current or connect these exact
recent bounds to that source with a proved signed identity.
