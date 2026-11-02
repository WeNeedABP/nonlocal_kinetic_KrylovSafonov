# A shift-closed Pareto age family and its actual current-scale identities

Date: 2026-11-02. Author: /root/signed_current.
Status: exact kernel and actual-source identities; written auxiliary current
comparison on the inherited weak-chronology interface, audit requested.
No fine physical-current upper bound or target resolution is asserted.

## PAC1. Normalize the age kernel before using it

For 0<epsilon<=1/2 and a>0 define

    k_(epsilon,a)(u)=epsilon a^epsilon/(a+u)^(1+epsilon), u>=0.

This is a probability age density. Its exact useful quantities are

    k_(epsilon,a)(0)=epsilon/a,
    int_l^infinity k_(epsilon,a)(u)du=(a/(a+l))^epsilon,
    ||k_(epsilon,a)||_2^2=epsilon^2/[(1+2epsilon)a]. (PAC1)

Use the SAME accepted actual path births b_r and old population as LAM:

    Z_(epsilon,a)(s)=sum_(r<=s) b_r k_(epsilon,a)(s-r),
    n_(epsilon,a)(s)=E[Z_(epsilon,a)(s)delta_(Z_s)].

The physical continuation and original source rate g_s remain unchanged.
Since the cumulative path birth weight is bounded by the old count weight,
the actual latent cap is

    n_(epsilon,a)<= (epsilon/a) mu.

The bounded compensator rate gives mass(n_(epsilon,a)(s))<=a_*.
These statements also hold in the retained-clock convention of PRV.

The kernel is a positive mixture of exponential kernels:

    k_(epsilon,a)(u)
       =int_0^infinity t exp(-tu)
           [a^epsilon t^(epsilon-1)exp(-at)/Gamma(epsilon)]dt.

The bracket is a Gamma probability density. This formula is an elementary
Gamma integral; no independent source is used for each mixture component.

For fixed epsilon>0, a decreasing to zero gives an approximate identity.
If epsilon also varies, the exact condition
epsilon log(1+delta/a)->infinity for every fixed delta>0 is needed for
its tail beyond delta to vanish. In particular epsilon=1/log(1/a)
does NOT concentrate the kernel. A formal small-epsilon limit alone
cannot substitute for this condition.

## PAC2. Terminal translation closes exactly within the same family

For every u,l>=0,

    k_(epsilon,a)(u+l)
       =eta k_(epsilon,a+l)(u),
    eta=(a/(a+l))^epsilon.                        (PAC2)

Hence the ACTUAL past part of the terminal-Doob numerator is exactly

    P_(epsilon,a,l)(s)=eta n_(epsilon,a+l)(s).

Its future remainder beta obeys

    0<=beta<=a_*(1-eta)mu,

by the preserved original A-source compensator. The old terminal addition
has 0<=d<=C l mu. Thus at every common observation, the terminal pair has
the exact form

    m_D=m+d, n_D=eta n_(epsilon,a+l)+beta.          (PAC3)

There are no separate young/old corrections and no large-cap entropy
estimate needed to compare their values. DST's attenuation, bounded
recent addition and old-addition inequalities give

 |F_D(s,s+l)-eta F_0,epsilon,a+l(s,s+l)|
       <=C[(1-eta)+l].                            (PAC4)

Here F_0 uses the physical CURRENT population at age parameter a+l, with
the SAME observation; it does not use a new physical future. The bound
uses uniform actual old/recent masses and is observation-independent.

## PAC3. The parameter derivative retains the exact physical death

Let

    D_(epsilon,a)(s)
       =(1+epsilon)sum_(r<=s) b_r
                   k_(epsilon,a)(s-r)/(a+s-r)

as a path weight, and use the same symbol for its phase measure. Direct
differentiation gives

    partial_a n_(epsilon,a)
       =(epsilon/a)n_(epsilon,a)-D_(epsilon,a),    (PAC5)
    T n_(epsilon,a)
       =c_n+(epsilon/a)S-D_(epsilon,a),            (PAC6)

where S is the actual RECEIVING source, c_n its state operator, and
T=partial_s+v.grad_x. Therefore

    (T-partial_a)n_(epsilon,a)
       =c_n+(epsilon/a)(S-n_(epsilon,a)).         (PAC7)

All identities first hold at fixed positive a and may be tested and
integrated in a on compact positive intervals. The old measure has
no a dependence. Kernel derivative bounds and the finite latent cap
justify differentiation; no regularity of the actual source rate in s
is needed.

With fixed common observation, r=n/m and
F=int m psi(r), the parameter derivative is

    partial_a F=(epsilon/a)int n log(1+r)
                            -int D_(epsilon,a)log(1+r). (PAC8)

This keeps the exact age-weighted death. It is not F/a.

## PAC4. A curved comparison has an exact large-entropy cancellation

Keep the same two-clock and fixed full-phase Student observation as LSC.
Let b=a+t-s and eta=(a/b)^epsilon. F_0,b denotes the physical entropy
with parameter b; P_0,b is its Student current. Its current-time equation
at FIXED b has the physical source/death in PAC6. Write
G_b=int m[r_b-log(1+r_b)], so 0<=G_b<=N_b.

At fixed terminal t,

    partial_s b=-1, partial_s eta=(epsilon/b)eta.

Combining PAC8 with the physical current identity gives exactly

 partial_s[eta F_0,b]
    =eta[P_0,b+C_0,b+L_v^0,b
                  +(epsilon/b)(B_source,b-G_b)+O_source,b]. (PAC9)

Here B_source,b=int S_obs log(1+r_b), and O_source,b is the old-flag
contribution. The entire epsilon F_0,b/b term cancels. Since
S_obs<=C_R m and |O_source,b|<=C_R N_b under the inherited fixed-R
finite-mark moderation,

    |(epsilon/b)(B_source,b-G_b)+O_source,b|
       <=C_R(1+epsilon/b).                        (PAC10)

No raw-position carrier estimate is required for this payment.
In particular it does not use a logarithm of the latent cap.

The terminal-Doob current-time identity is

    partial_s F_D=P_D+C_D+L_v^D-B_Palm.

Subtracting PAC9 gives a bounded VALUE defect equation with current
difference P_D-eta P_0,b and the exact displayed source remainder.
This is the Pareto analogue of DPT's cancellation. It does not leave
an extra positive copy of the large entropy after that cancellation.

## PAC5. A small-parameter lag-strip current transfer

Take l in [a/epsilon,2a/epsilon], contained in the allowed time buffer,
and a normalized smooth lag weight supported there. Then

    b=a+l comparable to a/epsilon,
    1-eta<=C epsilon log(1/epsilon),
    epsilon/b<=C epsilon^2/a.

The LSC fixed-terminal strip integration applied to the defect in PAC4
costs at most

    C[(1-eta)+l]/l
       <=C[1+(epsilon^2/a)log(1/epsilon)].

PRV's ONE Hilbert source-rate martingale and PAC1 give

    Palm budget <=C epsilon^2/a,
    optional state covariance <=C epsilon/sqrt(a).

The finite-A current birth has its exact terminal coefficient

    k_(epsilon,a)(l)=epsilon eta/b<=C epsilon^2/a.

The predictable state part has bounded recent mass. Common vertical heat
losses are uniformly paid by fixed-R Student scores, independently of
spatial blur. PAC10 pays the physical comparison's source remainder.
Since epsilon/sqrt(a)<=1+epsilon^2/a, the result is

 | int w_(a,epsilon)(l) int chi(s)
        [P_D,epsilon,a(s,s+l)
                     -eta(l)P_0,epsilon,a+l(s,s+l)] ds dl |
    <=C_(R,I,chi,w)
          [1+(epsilon^2/a)(1+log(1/epsilon))].     (PAC11)

Constants may be chosen uniformly for 0<epsilon<=1/2 while
2a/epsilon fits the fixed buffer. Both current-time and lag-boundary
terms are present, exactly as in LSC13. This is a SIGNED averaged
difference, uniform in the positive fine spatial observation scale.

The shifted coarse age a+l is allowed to vary with lag. The essential
additional derivative -partial_b F is included in PAC9; treating that
age as fixed in the strip would be an error.

## PAC6. Source escape and a useful limitation

On the fixed transverse compact carrier E, the inherited actual
postbirth estimate is bounded by C min(u,1) at age u, up to fixed
terminal margins. Therefore, for fixed epsilon in (0,1),

    n_(epsilon,a)(E)
       <=C int_0^infinity min(u,1)k_(epsilon,a)(u)du
       <=C_epsilon a^epsilon.                    (PAC12)

For the second bound, split at u=a and u=1. The first interval costs
O(a), the middle costs C epsilon a^epsilon/(1-epsilon), and the
last costs a^epsilon. At fixed R, RDG13 consequently pays the
raw-base receiving term by

    (epsilon/a) int S_R log(1+r_(epsilon,a))
       <=C_(epsilon,R) epsilon a^(epsilon-1).      (PAC13)

This is integrable in a near zero for fixed epsilon>0. The actual
narrow source limit and exact-base uniform-integrability argument
still force entropy divergence in the singular-source scenario.

Nevertheless PAC11 compares a terminal fine-age current to a physical
coarse-age current. It does not bound the physical current at age a
by itself. The smaller error epsilon^2/a compared with the reaction
epsilon/a is potentially useful only if that remaining fine face can
be paid. Dividing a relation in which eta multiplies BOTH the current
and entropy does not create a strict coefficient. PAC9 displays the
cancellation explicitly, so this family is not presented as a closure.

Next concrete test: seek a signed age-parameter telescope that connects
PAC11 to the physical age-a face while retaining the -partial_a F term
and all a-boundaries. If that telescope reproduces the same face with
coefficient one, record the obstruction rather than counting the
small epsilon twice.

## PAC7. The elementary age telescope still returns the fine face once

At a FIXED common physical observation, including positive spatial
regularization, let F_a(s) be the physical entropy and P_a(s) its full
physical transport current. Group the correctly retained source, state
and old terms into R_a. PAC7--8 give

    (partial_s-partial_a)F_a
       =P_a-(epsilon/a)F_a+R_a.

For any 0<a0<A, multiplication by a^(-epsilon) and direct integration
in a give the exact identity

 int_(a0)^A a^(-epsilon)P_a da
    =partial_s int_(a0)^A a^(-epsilon)F_a da
        +a0^(-epsilon)F_(a0)-A^(-epsilon)F_A
        -int_(a0)^A a^(-epsilon)R_a da.           (PAC14)

Both age boundaries are present. The fine entropy coefficient is exactly
ONE after division by a0^(-epsilon). The integrating factor works because

    partial_a[a^(-epsilon)F_a]
       =a^(-epsilon)[partial_a F_a-(epsilon/a)F_a].

Thus an age reparametrization or a sum of the existing defect identities
does not by itself prove a strict entropy recursion. On the other hand,
a genuinely independent upper current estimate of order epsilon^2/a
would have weighted integral only epsilon[a0^(-epsilon)-A^(-epsilon)],
which is a potentially favorable scale. PAC11 has that scale only for
a DIFFERENCE containing the coarse physical current, so it cannot yet
be substituted for that missing independent upper estimate.
