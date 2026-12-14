# A regularized gray slot has a paid native entropy energy

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **GEL38**.
Status: complete auxiliary proof, self-reconstructed; independent audit requested.
This is not an enhanced stable-reserve theorem and does not resolve the target.

## 1. Exact problem interface and unchanged physical law

Use the source constraints of QSL37, exact source
research/2026-11-23-selected-repair/notes/repair_quadratic_source_envelope_actual_law.md
(blob 6a6785bc7c7751d3f270abc2f932e53d56fc5a68), and the full actual
native ledgers of PTO37 version 2
(challenge_price_transport_and_pooled_native_action.md,
blob 9d9658fc62b7ef59c2feadd6a1236d3d38b14f60).
The Moreau objective and complete-current identity are QSE37,
potential_quadratic_source_envelope_relative_gap_and_current.md
(blob ffc8eb9089f566b50757e9585d72eb0c371b3139).
QRR37 version 2, blob e978ef57c3ccae83717a14998134b4a37c7ddf36,
specifies the exact native-energy allocation. These source texts were
read; the present proof below reconstructs its needed native estimates.

Fix one declared actual history of finite constant mass M, on [t0,t1],
with generator A=Y+L_q. Write

    Gamma_q(a)(z)=int q(z,w)|a(z+L_t w)-a(z)|^2 nu_sigma(dw).

Thus A(a^2)=2a A a+Gamma_q(a). This convention uses the oriented
Levy integral, not an extra factor 1/2. Evenness is at each sending
source; no source-receiver symmetry is assumed. Every actual receiving
mark, including full exterior tails and the inherited true exits, stays
in every generator and energy below.

The two original native fields satisfy

    0<=v_i<=1, v_0 v_1=0,
    A v_i>=-F(t)+delta J_i+rho B_i>=-F(t), i=0,1,      (G1)

where F>=0, and all scalar, curvature and chain-birth terms have their
original meanings. Let mu_t be the SAME actual marginal. Define

    W=v_0+v_1, U=v_0^2+v_1^2, g=1-U,
    G0=int g(t0)dmu_t0,
    D=M int_t0^t1 F(t)dt.                             (G2)

Disjointness gives 0<=U<=W<=1, so g is a nonnegative bounded
native field. G0 is the honest entrance defect, not declared zero.
Separate original cohort entrance times can be handled by applying
the same identities on each genuine history and adding the results.

All arguments are first at a fixed classical stage and positive
epsilon, where the composed tests are smooth. They pass by the same
finite-annulus/Dynkin localization as G1; nonnegative Bregman and
energy terms use monotone convergence. No auxiliary posterior law
is assigned the native action.

## 2. Gray mass, absolute action, and original energy

The exact square chain rule gives

    A g=-2 sum_i v_i A v_i-sum_i Gamma_q(v_i)
        <=2F(t).                                     (G3)

Consequently, for every t in the band,

    int g(t)dmu_t<=G0+2M int_t0^t F(r)dr.              (G4)

Let E0=int(1-W(t0))dmu_t0<=G0. The sum of the negative
parts of A v_i has history integral at most 2D, while its total
signed integral is int W(t1)dmu_t1-int W(t0)dmu_t0<=E0.
Therefore

    int_dt int sum_i |A v_i|dmu_t<=E0+4D<=G0+4D.       (G5)

The lower bound A U>=-2F+sum_i Gamma_q(v_i) similarly gives

    int_dt int sum_i Gamma_q(v_i)dmu_t<=G0+2D.         (G6)

Equation G3 also proves the absolute gray-source estimate

    int_dt int |A g|dmu_t<=3G0+10D.                    (G7)

Indeed its absolute value is at most
2 sum_i |A v_i|+sum_i Gamma_q(v_i), and G5-G6 apply.

These estimates do not turn a persistent O(1/H) gray mass into an
integrable O(1/H)/(T-t) error. A new device is needed for that issue.

## 3. An entropy estimate pays the square-root gray energy

Fix 0<epsilon<=1 and put

    w_epsilon=sqrt(g+epsilon),
    L_epsilon=log((1+epsilon)/epsilon),
    phi_epsilon(r)=int_0^r log((u+epsilon)/(1+epsilon))du,
                                           0<=r<=1. (G8)

The function phi is convex, decreasing and nonpositive, with
phi(0)=0 and -L_epsilon<=phi'(r)<=0. Its exact Bregman remainder is

    D_phi(a,b)
      =(a+epsilon)log((a+epsilon)/(b+epsilon))-(a-b)
      >=(sqrt(a+epsilon)-sqrt(b+epsilon))^2.           (G9)

For completeness, set y=sqrt((a+epsilon)/(b+epsilon)).
The difference between the two sides of G9, divided by b+epsilon,
is 2y(y log y-y+1)>=0.

The full jump chain rule, including the transport derivative, is

    A phi(g)=phi'(g) A g
           +int q(z,w) D_phi(g(z+L_t w),g(z))nu(dw).  (G10)

Because phi'<=0 and A g<=2F, the first term on the right is at
least -2F L_epsilon. Integrate G10 under the actual history and use
phi(g(t1))<=0 and -phi(g(t0))<=L_epsilon g(t0). Equations G9-G10
then give the uniform estimate

    int_dt int Gamma_q(w_epsilon)dmu_t
                    <=L_epsilon(G0+2D).              (G11)

The constant is exactly one with the convention above. There is no
negative feature power, native-stage constant, observer covariance,
raw source multiplier, or inverse terminal age on the right.

Keeping epsilon>0 is essential for this assertion. G11 does not
claim an epsilon-independent energy bound for sqrt(g). A direct
epsilon-to-zero limit may lose the logarithm.

## 4. Complete an exact square partition

Set a_epsilon=(1+epsilon)^(-1/2) and define THREE native features

    b_0=a_epsilon v_0,  b_1=a_epsilon v_1,
    b_2=a_epsilon w_epsilon.                          (G12)

They satisfy, pointwise on the original phase space,

    0<=b_j<=1,    b_0^2+b_1^2+b_2^2=1.               (G13)

The third feature overlaps the first two. A theorem requiring
pairwise-disjoint supports cannot silently be applied to these three
features. The original two fields and their source constraints G1
remain unchanged; no lower source inequality for b_2 is assumed.

Their full native energy is paid:

    int_dt int sum_j Gamma_q(b_j)dmu_t
       <=[(1+L_epsilon)/(1+epsilon)](G0+2D).           (G14)

This is the main additional resource supplied by the gray slot.

## 5. Its material current is paid, including its negative chain term

For any Moreau slot b_j, QSE source stationarity gives
0<=pi_j<=2(k+1)b_j, where k>=1 is the quadratic source penalty.
The gray square chain rule is exactly

    2w_epsilon A w_epsilon=A g-Gamma_q(w_epsilon).

Consequently

    int_dt int |pi_2 A b_2|dmu_t
      <=[(k+1)/(1+epsilon)]
          [3G0+10D+L_epsilon(G0+2D)].                (G15)

One can also write the entire material current in the original two
fields. Define

    beta_i=a_epsilon pi_i
       -a_epsilon (v_i/w_epsilon)pi_2,
    theta=a_epsilon pi_2/(2w_epsilon).

Then the following identity retains the complete gray chain debit:

    sum_(j=0)^2 pi_j A b_j
       =sum_(i=0)^1 beta_i A v_i
           -theta[sum_i Gamma_q(v_i)+Gamma_q(w_epsilon)]. (G16)

Both terms in beta_i are in
[0,2(k+1)v_i/(1+epsilon)], so

    |beta_i|<=2(k+1)v_i/(1+epsilon),
    0<=theta<=(k+1)/(1+epsilon).                      (G17)

Hence G5-G6 and G11 give a uniform lower bound for G16 by
-C(k+1)(1+L_epsilon)(G0+D), after history integration.
The same order bounds the absolute material current by G15 and G5.

The native energy charged here and any energy allocated in a
receiving-current inequality must be added with their actual
coefficients. G11 is a history budget, not an extra positive
physical-current reserve to be spent twice.

## 6. The three-slot Moreau functional and exact endpoint comparison

At one actual prior mu, with one fixed positive Gaussian K and
P=K mu, use p in (0,1/4], m=2/p, c=(k+1)/k. Define, for a feature b,

    Q_k(b;mu)=c inf_(s>=0){
       int P^(1-p)[K(s^m mu)]^p+k int(b-s)^2dmu}.

For the new features set

    Q3=sum_(j=0)^2 Q_k(b_j;mu),    Z3=Q3-M.            (G18)

The three source minimizations remain on the SAME ORIGINAL prior.
There is no independent source or Gaussian output population for
the gray slot. QSE gives Q_k(b)>=int b^2 and exact two-homogeneity.
Testing s=0 also gives Q_k(b)<=(k+1)int b^2.

Write Z2=Q_k(v_0)+Q_k(v_1)-int U and G=int g dmu.
The new gap obeys the EXACT decomposition and bounds

    Z3=[Z2+Zgray]/(1+epsilon),
    Zgray=Q_k(sqrt(g+epsilon))-(G+epsilon M),
    0<=Zgray<=k(G+epsilon M).                        (G19)

Thus

    Z2/(1+epsilon)<=Z3
       <=[Z2+k(G+epsilon M)]/(1+epsilon).             (G20)

Every term here is evaluated on the same prior. A coarse positive
two-slot gap is retained up to the factor 1/(1+epsilon). A fine
two-slot estimate transfers with at most k(G+epsilon M) extra error.
No quantitative Holder estimate for sqrt(g) is required for this
endpoint comparison. The uniform gray bound G4 pays that error.

These are value comparisons, not differentiated substitute currents.
The new complete current must be that of Q3 itself.

## 7. A new actual selector can use the same two original constraints

This paragraph is an adaptation of the exact QSL actual-law interface,
not an identification with QSL's previously chosen optimizer.

For fixed epsilon>0, k and p, the three b_j are smooth bounded
functions at each fixed classical stage. Each source minimizer exists
and is unique by the same strictly convex quadratic argument as QSL.
Its canonical equation is

    s_j+(B_j/k)s_j^(m-1)=b_j.

The zero-slot continuation for the first two slots is the original
(k+1)b_j^2. The third slot is positive everywhere, with
b_2>=sqrt(epsilon/(1+epsilon)), so it cannot disappear under a
nonzero prior. QSL's relaxed-graph continuity proof applies to each
of the three summands. With

    J_j=K(R_j^p), C_j=s_j^m K(R_j^(p-1)),
    Psi3=c sum_j[(1-p)J_j+pC_j+k(b_j-s_j)^2],

one has the globally bounded raw test

    0<=Psi3<=c[3+k sum_j b_j^2]=c(3+k).               (G21)

Its joint weak continuity and local physical regularity are exactly
the finite-sum versions of QSL's estimates; constants can depend on
the fixed positive epsilon during this existence construction.
The original colored cohorts still supply the old positive bands,
with their squared source values multiplied by 1/(1+epsilon).
The gray slot supplies its own positive lower source band.

The annular raw maximization is now for delta_w^2 Psi3, subject
to the SAME TWO original source constraints G1. Their strict
reference, at-most-one-active-constraint property and full native
J/B margin are not changed. Therefore the same SLO/RFL bounded-test,
time-lagged construction used in QSL constructs a NEW common
tag-blind actual law for Q3. The root must retain the original
legal annular/lag/tolerance order when invoking those construction
inputs. The old law is not asserted to optimize Q3.

All estimates G3-G17 depended only on the original source inequalities
and Dynkin's formula. They therefore hold on this new law as well.

## 8. Its literal current, and what is still not proved

On the new law, the variational envelope theorem gives exactly

    dQ3/dt
      =int sum_j pi_j A b_j dmu
          +int q sum_j P_Q,j dmu dnu+Copy3,           (G22)

where each P_Q,j is QSE's true-receiver completion

    P_Q,j=c P_power,s_j+c k[Delta(b_j-s_j)]^2.

Copy3 is the single deterministic Gaussian-covariance derivative,
summed over the three actual optimized slots. There is no additional
copy for the source minimization, gray transform or square partition.
Since sum b_j^2=1 identically, the baseline M has zero derivative.

QRR's receiving-energy allocation can now charge sum Gamma_q(b_j)
using G14. It must retain the literal receiving values and the gray
term in G16. The desired uniform enhanced stable reserve for an
exact square partition of THREE possibly overlapping features is
still UNPROVED. This note supplies the actual-law/source/endpoints
interface if such a reserve is established; it does not infer that
reserve from a mass partition.

## 9. Parameter accounting and next executable test

Suppose the inherited genuine entrance and scalar forcing give
G0+D<=C/H. Take k=p^(-a), H=p^(-b), with 0<a<b, and
epsilon=p^c for any c>a (c=b is allowed). The extra material and
native-energy costs are bounded by

    C p^(b-a)log(e/p),

and the extra fine-endpoint cost is at most

    C[p^(b-a)+p^(c-a)].

Both vanish. Thus the QPW conditional window
a<b<1-sigma/2+a sigma/2 is not destroyed by this gray completion.
The factor log(1/epsilon) is paid once by the actual entropy energy;
it is not an unweighted terminal-age integral of persistent gray mass.

The next mathematical test is the complete finite-mark receiving
current for three square-partition features, including strongly rare
and overlapping gray sources. In particular, a prior-level example
whose only defect was missing gray mass must be recomputed with
the actual third-slot optimum and literal third-slot receiving current.
A counterexample to that new complete static statement would still
need an actual-history realization before refuting a law-restricted
criterion, and would not by itself refute the classical PDE target.

