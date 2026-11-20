# The completed-clock current on the actual weighted rectangle

Date: 20 November 2026. Author: `/root/native_challenge`.
Status: exact application of CST34 and a source-weight diagnostic.
This is not a new strict communication inequality.

## 1. Exact question and sources

The completed-clock current theorem CST34, exact source
`3e57075fde0e92c2f4d89d4e52ba3076169c6988`, allows fully revealed-clock,
source-specific bounded tests through its tagged estimate C27. The
independent reconstruction is
`audits/challenge_audit_clock_native_current_transfer.md`, blob
`cf6961c298078d3927a28db1f9b786b3a81d87d0`.

The power-height rectangle uses a current-time weight
`psi(t)=exp(-gamma t)`, physical source times `0<t<T`, and observation
lags `epsilon<r<R`. Its finite-k first variations satisfy `0<=T_i<=1`.
The same original current's reference covariance is

    2b[Gamma_(t,r)+(Q-eta)D_r D_r^T],

where eta is variance amount, not the fraction of a Q mark. Thus apply
CST34 with its actual covariance amplitude `b_CST=2b`. The complete
clock is available through T+R. These are the actual rectangle weights;
there is no additional factor `r^(-1/2)` in this current pairing.

The complete current-target rectangle source at
`research/2026-11-19-duality-regularisation/notes/challenge_current_target_positive_rectangle_source_matching.md`,
blob `e0760d554a5a740c958cd6a54bbcff8a82896431`, was read, including
its original weighted source budget C8. The new power-height native
source and signed rectangle were also read; their exact local source
completion already avoids the debit estimated here.

## 2. A legitimate weighted bound with the entire clock retained

Let mu_i and j_i be the actual source parents and currents of CST34.
For fixed i define the once-paid original energy

    E_i^psi=E sum_(t,Q;t<T) int_0^Q psi(t)
                                  int |j_i|^2 dmu_i deta.       (CR1)

Suppose each conditional parent has mass at most M, as in CST34.
The current action of the rectangle is

    K_i^psi=-E sum_(t,Q;t<T) int_0^Q int_epsilon^R
       psi(t) int int T_i(t,Q,eta,r,y)
         j_i dot grad_(D_r) gamma_Sigma(y-Theta_r z)
                         dy dmu_i deta dr.                     (CR2)

All original histories and the full future clock may occur in T_i.
Apply C27 to the vector current `sqrt(psi)j_i` and test
`sqrt(psi)T_i`. The energy is exactly CR1 and the deterministic test
envelope is `sqrt(psi(t))`. Source times and lags lie in the declared
rectangle inside the longer horizon T+R. It follows that

    |K_i^psi|
      <= C b^(-1/2) sqrt(M E_i^psi)
          2(sqrt(R)-sqrt(epsilon))
                         sqrt[(1-exp(-gamma T))/gamma].        (CR3)

One may also derive CR3 directly by original-source Cauchy--Schwarz
with the psi-weight on both factors. The subsequent bare-clock Palm
calculation has no source posterior left in it. In particular CR3
does not assume a future-conditioned source compensator.

Summing two colours and using Cauchy--Schwarz in i gives, with
`E_J^psi=E_0^psi+E_1^psi`,

    |K_0^psi+K_1^psi|
      <= C b^(-1/2) sqrt[M E_J^psi R/gamma].                     (CR4)

The exact factors in CR3 may be retained. No problematic endpoint
singularity occurs as epsilon decreases to zero. A genuinely additional
age factor r^(-1/2) would invalidate this conclusion and is not present
in CR2.

## 3. What the native original source budget buys

For F(u)=u^(-p), the actual KW bridge gives CST34 C23:

    E_J^psi <=2 Lambda_* [p/(p+1)] B_original^psi,               (CR5)

where B_original is the original UNWEIGHTED transformed-height birth,
counted once per actual atom. The total bridge birth includes possible
initial-germ, orthogonal and revelation curvature and is bounded by the
full original Bregman jump source. The current itself uses only the
continuous KW cross bracket.

Under the native sum/own-birth hypotheses and true stopped receiver
convention of the cited C8 budget,

    B_original^psi
      <=delta_birth+delta_sep
         +(c0/gamma)(1+delta_sep)(1-exp(-gamma T)).             (CR6)

This also follows by weighted Ito when the stopped total feature mass
m has `m(0)>=1-delta_birth`, `m<=1+delta_sep`, and
`dm>=-c0 m dt+dB_original`: the identity
`psi(T)+gamma int_0^T psi=1` cancels the mass-one contribution.
If the sum bound is only known on the alive population, the true
receiver/exit terms must be included explicitly before using CR6.

For gamma=1/(4R), CR4--6 yield

    |K_0^psi+K_1^psi|
      <= C_(d,p,Lambda_*) b^(-1/2) R
                     sqrt[delta_birth+delta_sep+c0 R(1+delta_sep)].
                                                               (CR7)

Thus CST34 does rigorously control the existing bounded tagged current.
It reproduces a square-root original-capacity scale. It does not improve
that scale merely by retaining the future clock. In the own-birth/native
limit and at fixed parameters, the certificate is of order
`b^(-1/2)sqrt(c0) R^(3/2)`.

For comparison, the explicit full-phase two-large-future-mark coarse
certificate in `duality_power_coarse_receiver_and_scale_gate.md`, blob
`36b1a461c0824f4f059e242860432b857ba2de07`, is of order

    2^(-1/k) b^sigma R^(3+2sigma)(1+C tau A R)^(-p),

under that note's actual common-past core premises. At fixed parameters,
the ratio of these particular upper/lower CERTIFICATES therefore grows
as `R^(-3/2-2sigma)` when R decreases. This is not a lower bound on the
true current cost, a proof that all parameter choices fail, or a target
counterexample. It explains why CR7 alone does not close that comparison.

## 4. Why posterior-weighted source cannot be silently substituted

The favorable overlap source is

    S^psi=E sum_(t,Q) int_0^Q int_epsilon^R psi(t)
                      sum_i int T_i(t,Q,eta,r,y) B_i(dy) dr deta,
                                                               (CR8)

with the exact singular entropy secants in place of a frozen first
variation at a positive source jump. CR5 is paid by the unweighted
original birth, whereas CR8 is tested by the actual posterior and also
integrated over lag. A bound `0<=T_i<=1` gives the upper inequality in
the wrong direction for replacing CR5 by CR8.

The mismatch can already occur in a genuine constant-row arithmetic
Brownian mark with complementary bounded heights. This diagnostic is
not a native sharp family and does not claim to satisfy its two own-birth
anchor conditions.

Take one-dimensional W_s standard Brownian motion on 0<=s<=1 and let

    u_0,1=2+epsilon_0 sin W_1,       0<epsilon_0<1/2,
    u_1,1=L-u_0,1,                  L>=5.

Then the actual arithmetic martingales are

    U_0,s=2+epsilon_0 exp[-(1-s)/2]sin W_s,
    U_1,s=L-U_0,s.                                         (CR9)

They use one common actual row A=1 and have exactly constant sum L.
For any fixed common positive Gaussian observation, the colour-0
feature lies between two positive constants, while colour 1's feature
is comparable to L^(-p). The raw observation carrier is identical, so
pointwise in the output

    T_0<=C L^(-p(k+1)),       T_1<=1.                     (CR10)

The colour-0 source-current energy integrated over s is bounded below
by `c epsilon_0^2`, independently of L, since its KW derivative is
`epsilon_0 exp[-(1-s)/2]cos W_s`. The total colour-0 birth is bounded
above and below by constants times epsilon_0^2. Colour 1's birth is
at most `C epsilon_0^2 L^(-p-2)`. Therefore, for a fixed finite lag
interval of length H, its posterior-tested birth satisfies

    S <= C H epsilon_0^2
                   [L^(-p(k+1))+L^(-p-2)],
    E_J >=c epsilon_0^2.                                (CR11)

Hence no universal source comparison `E_J<=C S/H` follows from the
actual one-mark product equations, shared carrier, bounded heights,
complementary sum, or uniform ellipticity alone. The true current
pairing in this example may itself be much smaller than CR7; the
diagnostic isolates the loss from using the global bound T_i<=1.

## 5. The precise source-relative alternative

A source-relative estimate can instead keep T_i inside the joint
source/output integration and use Cauchy--Schwarz with the ACTUAL
weighted birth. Its other factor then contains the posterior-weighted
Gaussian score. Gaussian tail bounds pay that factor by the same
native entropy-history quantity, or the exact local matrix identity
pays the current with a fraction of the Fisher and source together.
Both are genuine same-law mechanisms. Neither is an application of
CST34 with an unchanged once-paid unweighted E_J.

The new power-height local completion already takes the stronger second
route and avoids CR7 entirely. CST34 remains useful for spatial/time
regularity of the signed current and for bounded tagged source tests.
To improve the strict rectangle gate it must be combined with a new
estimate of the actual coefficient-score residual or a source-relative
geometric comparison. Restoring CR7 on the adverse side would surrender
a gain that the exact local source completion has already achieved.
