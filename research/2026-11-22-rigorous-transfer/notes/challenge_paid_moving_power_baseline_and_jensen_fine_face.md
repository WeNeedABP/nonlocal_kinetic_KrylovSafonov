# A paid moving power baseline and its zero Jensen fine face

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **MPB35**.
Status: proved native baseline-variation and observation estimates;
independent audit requested. A relative current for the corrected
functional remains unproved.

## 1. One actual conservative law and the original cap fields

Use DCC/PGC on the same conservative phase law mu_t of mass M:

    0<=u_i=1-f_i/H<=1,       u_0u_1=0,
    A u_i>=-C/H+(delta/H)J_(f_i),
    A u_i>=0 where u_i=0,
    A=partial_t+v.grad_x+L_q.                                (M1)

The second source statement follows from the literal inactive maximum
of f_i. All fields and rows are the actual global classical ones; all
true receiving marks are retained. Fix c>=2, and define

                 U_c(t)=int[u_0(t,z)^c+u_1(t,z)^c]mu_t(dz).

Thus 0<=U_c<=M. At native zero-gray starts assume

                            U_c(0)>=M-epsilon_0.              (M2)

For GCP/ZBU own births, epsilon_0 tends to zero in the fixed-alpha
classical approximation; for example `1-(1-f/H)^c<=c f/H`
gives the explicit initial bound. The initial term epsilon_0 is
kept throughout. A positive gray reservoir cannot be discarded.

Exact sources are PGC35
`contact_pooled_cap_gray_height_and_all_exponential_sources.md`,
**d51f6af0382a6a33828fdc439d07c9addbe04fd8**, and PNS35
`contact_signed_sum_of_power_norms_and_gray_boundary.md`,
**4ecf79fe9a8d8b3228c8e5a10491035b24c0ef3a**. The latter was
audited at **fefb68e166b5bd20fa7b92e42898cf4baeaf80f9**.

## 2. Both signs of the baseline variation are paid

The full convex chain rule gives, at an active source,

    A(u_i^c)>=-(cC/H)u_i^(c-1)
       +(c delta/H)u_i^(c-1)J_(f_i)+B_(c,i),
    B_(c,i)=int[u_i'^c-u_i^c-c u_i^(c-1)(u_i'-u_i)]q nu>=0.   (M3)

At an inactive source the same nonnegative birth remains and there
is no adverse source term. Since at most one u_i is positive and
u_i^(c-1)<=1, summation and actual Dynkin give

                            U_c'(t)>=-cCM/H.                  (M4)

At a fixed classical stage this derivative is an ordinary integrable
calendar density; equivalently the argument uses its signed derivative
measure. Its negative variation is at most cCMT/H. Since U_c(T)<=M
and M2 holds, its positive variation is at most that amount plus
epsilon_0. Hence

    int_0^T (U_c')_-dt<=cCMT/H,
    int_0^T (U_c')_+dt<=epsilon_0+cCMT/H,
    Var_[0,T] U_c<=epsilon_0+2cCMT/H.                         (M5)

The same proof also retains the stronger receiving-resource ledger

    int_0^T int[sum_i B_(c,i)
           +(c delta/H)sum_i u_i^(c-1)J_(f_i)]dmu_t dt
                               <=epsilon_0+cCMT/H.            (M6)

These estimates concern the original complete field and its actual
calendar law. They are not a conditional source estimate under an
observed posterior.

## 3. The corrected functional is a nonnegative Jensen gap

At a common Gaussian observation K_Gamma, fix 0<p<=1/4 and k=c/p.
Let

    P=K_Gamma mu_t,       a_i=K_Gamma(u_i^k mu_t),
    N_p=int P^(1-p)[a_0^p+a_1^p],
    Z_p=N_p-U_c(t).                                           (M7)

This corrects PNS's signed functional N_p-M by its ACTUAL moving
unobserved power moment. For the original posterior
`pi_y(dz)=K_Gamma(y-z)mu_t(dz)/P(y)`,

    Z_p=sum_i int P(y){||u_i||_(L^k(pi_y))^c
                                  -int u_i^c dpi_y}dy>=0.     (M8)

The inequality is the monotonicity of probability L^q norms,
because k>=c. No posterior has been refitted. At zero observation
scale the functional has exactly zero fine face, including the
gray states. Native two-atom zero births have U_c(0)->M and give
the same positive coarse gap as PNS.

The number c stays FIXED if p varies and k=c/p. Therefore U_c
has no extra p derivative. PNS's favorable decreasing-p KL term
is inherited exactly by Z_p.

In the calendar identity for Z_p, the new term is -dU_c. Its adverse
part is the actual positive measure d(U_c)_+, whose total is bounded
by M5. This is a legitimate small source debit at fixed c as H grows.
It does not change a current lower bound expressed in N_p into one
expressed in Z_p. Such a substitution would still add the unobserved
baseline to its clock and is not made here.

## 4. A quadratic fine-face estimate without support separation

At a fixed classical stage suppose the two fields are globally
Lipschitz with constant L in the observation coordinates. This is
available for the GCP fields, which are constant outside a compact
phase box; the constant may depend on that stage. A common bounded
free-transport change of coordinates only changes L by a fixed factor.

For a random variable A in [0,1], k>=c>=2, and m=E A,

    ||A||_k^c-E A^c
       <=(c/2)[||A||_k^2-m^2]
       <=(c/2)(k-1)||A-m||_k^2.                               (M9)

For completeness, the last inequality follows by differentiating
`F(s)=||m+s(A-m)||_k^2`: Holder gives
`F''(s)<=2(k-1)||A-m||_k^2`, while F'(0)=0. Positive
regularization justifies the formula at zeros. The first inequality
uses E A^c>=m^c and the Lipschitz constant c/2 of x^(c/2) on [0,1].

Apply M9 conditionally to A=u_i(z), and compare m to u_i(y).
Conditional Jensen and the triangle inequality give

    ||A-m||_k^2<=4[int|u_i(z)-u_i(y)|^k dpi_y]^(2/k).

Holder in y, followed by the ORIGINAL Gaussian source/noise law,
then gives

    int P ||A-m||_k^2
       <=4 M^(1-2/k)
          [int mu_t(dz)g_Gamma(y-z)|u_i(z)-u_i(y)|^k dy]^(2/k)
       <=C_n L^2 k M ||Gamma||.                               (M10)

The last step uses the elementary Gaussian k-th moment bound
`(E|Gamma^(1/2)Z|^k)^(1/k)<=C_n sqrt(k)||Gamma||^(1/2)`.
Thus

                           0<=Z_p<=C_(c,n) L^2 k^2 M||Gamma||. (M11)

No lower bound on u_i, no derivative of its logarithm, and no
separation of the two support sets is used. In particular this
bound includes within-color height fluctuations near u_i=0.

For a deterministic kinetic Gaussian with
`||Gamma_T(t)||<=C(T-t)^(2/sigma)`, fixed p gives the fine-face
power 2/sigma>1. If k(t) grows at most a power of log(1/(T-t)),
M11 still gives `Z_p=o((T-t)^gamma)` for every gamma<2/sigma.
All derivative constants remain fixed at this classical stage.

The same estimate can be averaged over an independent revealed
future covariance whenever its first norm moment is finite. In
particular the capped CFC35 observer has
`E||Gamma_T(t)||<=C(T-t)^(2/sigma)` and obeys the same conclusion.
The full untruncated stable-subordinator covariance has no such first
moment, so M11 is not averaged over that law without a separate bound.

## 5. Exact remaining current requirement

The PNS scalar source costs at most 2cCM/H. Together with the
adverse moving-baseline measure in M5, it has total at most
`epsilon_0+3cCMT/H` on the declared window. These are genuine
calendar debits on one actual law.

A useful closing inequality would now have to control the COMPLETE
observed current/copy in terms of Z_p, its actual height-level or
parameter derivatives, and these paid debits. Neither the previous
relative clock for N_p nor the passive revealed-floor comparison
has been proved in this corrected form. The nonbinary NFK35 and
regularized-zero-face ZPC35 tests caution against discarding that
distinction.

M5, M8, and M11 repair a baseline/face issue and retain an exact
source payment. They do not resolve the current/copy interface or
the authoritative Holder problem.
