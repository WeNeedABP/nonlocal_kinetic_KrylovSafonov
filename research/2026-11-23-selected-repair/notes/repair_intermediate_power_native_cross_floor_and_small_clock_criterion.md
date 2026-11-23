# A native intermediate-power floor and a sufficient fractional copy scale

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **IPC37**.
Status: proved native fine-floor and shrinking-covariance coarse estimates;
conditional complete-current closing criterion. No shared-receiver/copy
comparison or unrestricted regularity theorem is claimed.

## 1. Exact inputs, actual fields and fixed parameters

Use IPF35 `70e26e371c0f9e102cdb6995ff78046a0bc8a26f`, its audit
`e6c6f608ad3b0cdbf485434f654274cbfa738f37`, and IPJ37
`dbab1a19e0c740898338632ca84c38be0a37c33e`. The fixed-c baseline
source is MPB35 `4e437d99318afbef62b53d73116b5ac553331a01`, whose
matching audit `315027eb8efdbea2a1eb079d0ad3d2d2c5fbf326` was read.
Read also the full NCF35 source
`6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, its native sources and
the independent audit already recorded there; the full JEM35 source
`c5d03e8118dcee2dbfcb4ab87d0aea1b8eecc1b1`; and CFC35
`9b4d41fb047eb8281481c3d0de39505b6f4ad87a`.

Normalize the actual conservative pooled mass to one. Fix a permitted
native horizon T>0, r>1, a_0=c-r>=1, and c>=2. For 0<p<=p_0<=1/4 set

    k=r+a_0/p,       c=r(1-p)+kp,
    b_i=K(u_i^r mu), a_i=K(u_i^k mu), P_r=b_0+b_1,
    N=int sum_i P_r^(1-p)a_i^p,
    U_c=int sum_i u_i^c dmu,       Z=N-U_c.

The actual caps satisfy u_i=1-f_i/H, u_0u_1=0, and the original
source-feasible law has

    sup_(0<=t<=T) int D dmu_t<=M_D,
    D=min(f_0,f_1)=f_0+f_1-H,                               (C1)

with M_D structural, including the small own-birth error. This follows
from the two own-height ledgers; it does not charge the inactive H cap.
All fields, priors and receiving values remain those of that one law.

## 2. Split the gap into within-color and opposite-color parts

The following is an exact decomposition:

    Z=W+C_cross,
    W=sum_i int[b_i^(1-p)a_i^p-K(u_i^c mu)],
    C_cross=sum_i int[(b_0+b_1)^(1-p)-b_i^(1-p)]a_i^p.       (C2)

Both terms are nonnegative. Holder proves the sign of W. Since k>=r,
a_i<=b_i, so

    W<=int sum_i(u_i^r-u_i^c)dmu
      <=a_0 int D/H dmu<=a_0 M_D/H.                        (C3)

The scalar inequality used here is
u^r(1-u^a_0)<=a_0(1-u), 0<=u<=1. At a common H plateau the
left side is zero. At an active source 1-u=D/H.

Subadditivity of x^(1-p) gives a useful upper bound for the other term:

    C_cross<=sum_(i!=j) int a_i^p b_j^(1-p).                 (C4)

Thus the within-color component need not be forced to zero before
using native opposite-color geometry. Its actual size is O(1/H),
independent of k and p. This is not a replacement of Z by C_cross
inside a current identity; C2 and both terms are kept.

## 3. Unequal-exponent same-prior Gaussian moment

Fix one ordered opposite pair and put

    R_ij=a_i^p b_j^(1-p),
    Q_i(dz|y)=K(y-z)u_i(z)^k mu(dz)/a_i(y),
    Q_j(dz|y)=K(y-z)u_j(z)^r mu(dz)/b_j(y).

Let Pi_ij=R_ij(y)dy Q_i(dz_i|y)Q_j(dz_j|y), with own Gaussian
noises xi_l=Gamma^(-1/2)(y-A_t z_l). Define

    h_i=k log(1/u_i),       h_j=r log(1/u_j).

For 0<theta<1/2, let
B_theta(y)=int K(y-A_t z)exp(theta|xi|^2)dmu(z).
Conditional Holder with exponents p and 1-p gives

    E_(Q_i) exp[p h_i+theta p|xi_i|^2]<=a_i^(-p)B_theta^p,
    E_(Q_j) exp[(1-p)h_j+theta(1-p)|xi_j|^2]
                                      <=b_j^(-(1-p))B_theta^(1-p).

Multiplication by the LITERAL R_ij cancels the two slot masses.
Gaussian integration therefore proves

    int exp[p h_i+(1-p)h_j
             +theta(p|xi_i|^2+(1-p)|xi_j|^2)]dPi_ij
                                      <=(1-2theta)^(-n/2).  (C5)

No new posterior is fitted. This is JEM's same-prior argument with
the two unequal exponents summing to one. Its constant is independent
of p. Since p<=1/2, the noise term in C5 dominates theta p times
the sum of both own-noise squares.

## 4. Uniform native opposite-color fine bound

NCF's complete active-pair geometry says

    f_i(z_i)+f_j(z_j)
       >=c_phi[(2 log 2)^(-1)log(1/d_0(z_i,z_j))-2c_0].

Consequently, with

    m_p=min(kp,r(1-p)),
    q_(H,p)=m_p c_phi/(2H log 2),

the height term in C5 is at least

    q_(H,p)log(1/d_0)-2m_p c_phi c_0/H.                     (C6)

Here 0<m_*<=m_p<=m^* with constants depending only on the fixed
r,c,p_0. In particular q_(H,p) is comparable to 1/H, uniformly p.

If the Gaussian has intrinsic noise radius rho as in NCF N10,
then d_0(z_i,z_j)<=C_1 rho(1+sqrt(S)), S=|xi_i|^2+|xi_j|^2.
As in NCF's exact scalar minimization,

    theta p S-q log(1+sqrt(S))
                >=-(q/2)log[2(1+q/(2theta p))].

Inserting this in C5 proves for every rho in (0,1]

    int R_ij<=C_theta exp(2m_p c_phi c_0/H) C_1^q
                  [2(1+q/(2theta p))]^(q/2) rho^q.         (C7)

The constant is uniform in the native classical stage, cap radius,
actual prior and H except through the displayed quantities. NCF's
active-set exclusion of impossibly close pairs is retained; no
small-alpha expansion is extended below its valid range.

For the capped RTO observer of intensity at most a fixed constant,
the normalized positive covariance moments are uniformly bounded by
Poisson domination. At age tau, rho=tau^(1/sigma), and the random
C_1 has a fixed positive moment. For H large enough, Jensen gives
E C_1^q<=exp(Cq), uniformly in the observer intensity below that bound.

A fixed terminal-chart floor epsilon I can be included on all ages
tau>=tau_f provided

    epsilon<=c_T tau_f^(2(1+sigma)/sigma).                    (C8)

Indeed its physical spatial and velocity standard deviations are
then within a fixed multiple of the intrinsic scales; it only adds
a bounded amount to the normalized covariance majorant. Thus C3--C7
give the averaged bound

    Zbar(t)<=a_0 M_D/H
       +C exp{(C/H)[1+log(1+1/(Hp))]}
                                      tau^(q_*/(sigma H)),  (C9)

where q_*>0 is structural and all constants are independent of p,H,
the classical stage and the chosen sufficiently small floor epsilon.

Choose B=a_0 M_D+1. There is an explicit positive fine age tau_f
such that the second term of C9 is at most 1/H and

    Zbar(T-tau_f)<=B/H,
    log(T/tau_f)<=C[H log(CH)+log(1/p)],                       (C10)

after harmless enlargement of C and ensuring tau_f<=min(1,T/2).
This is a fine FLOOR for the actual complete gap, not a claim that
its within-color part has been deleted.

## 5. A shrinking covariance of order p keeps a positive coarse gap

Let beta=sigma/2 in (0,1), and choose the actual observer intensity

    c_obs=c_* p^beta,              c_*>0 fixed.               (C11)

The cap amplitude A is fixed. Under the variance-mark substitution
a=p b, the RTO Poisson measure becomes one fixed measure N_0 of
intensity proportional to c_* ds b^(-1-beta)db, and exactly

    Gamma_p(t)/p
      =int_(t,T) min(b,A(T-s)^(1/beta)/p)L_sL_s^T N_0(ds,db). (C12)

At the coarse time t=0, for all p<=p_0 these matrices lie between
the positive almost-sure matrix at p_0 and the finite almost-sure
uncapped stable covariance. Therefore fixed m_0,M_0>0 can be chosen
so that, with probability at least rho_0>0,

    m_0 I<=Gamma_p(0)/p<=M_0 I                             (C13)

simultaneously for every p<=p_0. This uses only the two-window
positivity and almost-sure finiteness, not positive moments of the
uncapped stable covariance. Choose also epsilon<=p; the floor then
enlarges only the upper bound in C13 by one.

For exact saturated two-atom own births of fixed masses w_i>0,
write P_i=w_i K_(p Sigma)(.-z_i), with Sigma in the compact band
C13. The normalized native anchor difference lies in a fixed compact
set bounded away from zero. The Gaussian geometric-mean integral is

    int P_i^p P_j^(1-p)
      =w_i^p w_j^(1-p)
          exp[-(1-p)(z_i-z_j)^T Sigma^(-1)(z_i-z_j)/2],      (C14)

which is bounded below uniformly as p decreases. Its normalized
output distribution is Gaussian with covariance p Sigma and mean
p z_i+(1-p)z_j. Uniformly for small p, at least half its mass lies
where P_i<=P_j: the log likelihood ratio there has mean of negative
order 1/p and standard deviation of order 1/sqrt(p).

On that region, setting t=P_i/P_j<=1 gives

    (P_i+P_j)^(1-p)P_i^p-P_i
       =P_i^p P_j^(1-p)[(1+t)^(1-p)-t^(1-p)]
       >=(sqrt(2)-1)P_i^p P_j^(1-p).

Both color contributions to Z are nonnegative. Hence C13--C14 give

    Zbar(0)>=z_*>0,                                        (C15)

with z_* independent of small p and H. The actual classical native
births converge to this saturated two-atom datum after H,p are fixed;
choose that stage last, including k f_i(0)/H->0. The strict lower
bound survives. No unscaled uniformly nondegenerate covariance has
been assumed: the power p compensates the Gaussian overlap at
covariance scale p.

## 6. A sufficient COMPLETE current premise and its stopping proof

Suppose the following EXTRA premise is proved for the actual IPJ
epsilon-floor source-feasible law, including every field reaction,
all receiving tails, original source terms and the literal copy:

    d Zbar>=-C p E_N[kappa_N^sigma N_K]dt-dnu_H,
    nu_H([0,T])<=C_*/H+epsilon_stage,                         (C16)

at least while Zbar>B/H. The constants C,C_* are independent of
p,H,epsilon and the classical stage, apart from the displayed
epsilon_stage. This is NOT inferred from the frozen IPG clock or
from the paired sinusoidal calibration.

IPJ's inverse-clock estimate, association and N<=2 imply under C11

    C p E[kappa_N^sigma N_K]<=C' p^(1-beta)/(T-t).            (C17)

C15 and C10 force a first crossing of the floor B/H no later than
T-tau_f, once H is large. Integrate C16 only up to that crossing.
Its logarithmic age is bounded by C10, so

    z_*-B/H
      <=C' p^(1-beta)[H log(CH)+log(1/p)]
                            +C_*/H+epsilon_stage.           (C18)

First choose H large enough for the fixed H^(-1) terms to be small.
Then choose p small. Since beta<1,
p^(1-beta)log(1/p)->0, and the right side becomes smaller than the
fixed left-side gap. Choose tau_f by C10, then epsilon satisfying
C8 and epsilon<=p, and finally the native classical stage. This
is a strict contradiction at a POSITIVE fine age; no singular-age
law limit or unregularized raw optimality is needed.

More generally the same proof works with any complete calendar
coefficient gamma(p) satisfying gamma(p)log(1/p)->0 at fixed H.
The absolute Cp N clock in C16 is sufficient; a stronger pZ theorem
is not required for this stopped criterion.

## 7. What a fractional copy reserve would need to prove

If the COMPLETE IPF receiving current retained a copy reserve of
size c_* p^(sigma/2), while leaving the honest rough Cp kappa^sigma N
clock and the paid fixed-c baseline/source measure, C11--C18 would
close the native contradiction. Thus an order-one reserve would be
more than necessary. The scale p^(sigma/2) is especially natural:
it produces coarse covariance of order p and loss p^(1-sigma/2).

The proved local rare-posterior calibration of order p does not
establish this stronger full-stable reserve. The new source-honest
odd-receiver calculation likewise is not a prior-uniform theorem.
The paired mean-changing branches, true upper cap, unequal base
tests, and actual unbounded Euler weights must still be controlled
in the same complete current before C16 can be invoked.

This note proves C2--C15 and the conditional implication C16--C18.
It identifies a concrete sufficient scale without claiming that the
necessary shared-receiver estimate has already been obtained.
