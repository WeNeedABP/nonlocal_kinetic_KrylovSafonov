# Full small-jump spatial response from one finite-entropy source

Date: 2026-10-28. Author: `/root/entropy_approximation`.
Status: new auxiliary operator theorem, not an unconditional regularity
claim. The source law and all coefficient multipliers remain fixed; no
change of its generator or replacement by an approximating law is made.

Input: TSR1--TSR4 in
`counterexample_probe_temporal_shell_entropy_response.md`, source blob
`e97df36ad70c8243db8c132d1a28d837871bcfcd`, independently audited in
`counterexample_probe_temporal_shell_response_analytic_audit.md`.
The direct level-set summation below was suggested independently by
`/root/counterexample_probe` after the author proposed interpolation and
Yano extrapolation. The elementary proof makes the precise tail requirement
visible and avoids importing an extrapolation theorem.

## FTO1. Setting and statement

Keep TSR's free isotropic kinetic baseline of order 0<sigma<2, x on the
normalized d-dimensional torus, finite time interval [0,T], and probability
reference pi(v)=c(1+|v|^2)^(-(d+sigma/2)/2). Put

    dmu=dt dx pi(v)dv,     dnu=dt dx,
    a=min(1/2,2-sigma)>0.

For k>=1 let E_k={2^(-k)<=|w|<2^(1-k)}. These shells partition 0<|w|<1
up to null boundaries. Let B(t,x,v,w) be any bounded measurable multiplier,
even in w; fix ||B||infinity<=1 for notation. Define the linear response
operator

    T_k f = 1_[0,T] int_(E_k) R_w[pi f B_w] nu_sigma(dw),
    nu_sigma(dw)=|w|^(-d-sigma)dw,

where sources are zero-extended in time and R_w is TSR's causal projected
free operator. Its outputs have zero spatial mean at each physical time.
The existing estimates imply

    ||T_k f||_(L1(dnu))<=C ||f||_(L1(dmu)),
    ||T_k f||_(L2(dnu))<=C 2^(-a k)||f||_(L2(dmu)).       (FTO1.1)

If

    integral |f| log(e+|f|) dmu < infinity,                (FTO1.2)

then the sum of responses over ALL small increment shells converges
ABSOLUTELY in L1([0,T] times T^d):

    sum_(k>=1) ||T_k f||_L1 < infinity.                  (FTO1.3)

In particular the actual coefficient-dependent small-jump response is
well-defined by this L1 sum, and

    ||sum_(k>=J) T_k f||_L1 ->0 as J->infinity.            (FTO1.4)

The conclusion is stronger than summing the separate TSR4.2 bound, whose
term E/log(2^k) would produce a divergent harmonic series. Its proof uses
one COMMON source f across all shells before performing entropy truncation.

The sums and constants below also apply with any subcollection of shells
or any shell-dependent bounded B_k. They do not require a separated
increment factor, a rank bound, or coefficient smoothness. General bounded
B is restored by multiplying the estimates by ||B||infinity.

## FTO2. Elementary two-norm sum for one amplitude level

Write

    f_-=f 1_(|f|<2),
    f_j=f 1_(2^j<=|f|<2^(j+1)),     j>=1,
    M_j=integral |f_j| dmu.

The low part lies in L2, with squared norm at most 2||f||1. The high
levels satisfy ||f_j||2<=2^((j+1)/2) sqrt(M_j). On the output window,
Cauchy--Schwarz in time-space and (FTO1.1) give

    ||T_k f_j||1
       <=min(C M_j, C_T 2^(j/2) sqrt(M_j) 2^(-a k)).     (FTO2.1)

For A,D>0 and b>0, splitting at the last integer k with D exp(-b k)>=A
gives

    sum_(k>=J) min(A,D exp(-b k))
       <=C_b min(D exp(-b J),
                  A[1+log_+(D exp(-b J)/A)]).            (FTO2.2)

If the first term is already below A, only the geometric tail occurs;
otherwise the number of constant terms is at most
1+b^(-1)log(D exp(-b J)/A), followed by a geometric tail. This proves
the inequality in both cases, with a constant depending only on b.
Applying it at J=1 in (FTO2.1) yields, for M_j>0,

    sum_(k>=1)||T_k f_j||1
       <=C_T M_j[1+j+log_+(1/M_j)].                      (FTO2.3)

Zero-mass levels contribute zero. The low part's shell sum is bounded by
C_T sqrt(||f||1) using the L2 geometric series.

## FTO3. The discrete mass entropy is paid by the ordinary source entropy

Let M=sum_(j>=1)M_j<infinity. The first moment sum j M_j is finite by
(FTO1.2). If M>0, let p_j=M_j/M and q_j=2^(-j), j>=1. The elementary
relative-entropy inequality for probability vectors gives

    sum p_j log(1/p_j) <= (log 2) sum j p_j.              (FTO3.1)

One can first group all indices beyond a finite cutoff into one atom and
then pass to the limit; the finite first moment controls the right side.
Since log_+(1/M_j)<=log(1/p_j)+log_+(1/M),

    sum M_j log_+(1/M_j)
       <=(log 2)sum j M_j+M log_+(1/M).                  (FTO3.2)

Moreover sum j M_j<=C integral |f|log(e+|f|)dmu, and
M log_+(1/M)<=1/e. Equations (FTO2.3)--(FTO3.2), the low-part geometric
bound, and Tonelli prove (FTO1.3). For example one resulting nonhomogeneous
bound is

    sum_k ||T_k f||1
       <=C_T[1+sqrt(||f||1)
                    +integral |f|log(e+|f|)dmu].        (FTO3.3)

This form is sufficient for probability-density sources; rescaling f gives
the usual homogeneous bound in the L log L Luxemburg norm if desired.
No rescaling is needed for the convergence statement.

## FTO4. The uniformity requirement is entropy-tail control

Absolute convergence already proves (FTO1.4) for each fixed source. The
following decomposition specifies a sufficient UNIFORM version. For K>=1
write f=f^lo_K+f^hi_K with f^lo_K=f 1_(|f|<2^K). Then

    sum_(k>=J)||T_k f^lo_K||1
       <=C_T 2^(-a J) 2^(K/2) sqrt(||f||1).              (FTO4.1)

For the high part, put M^hi_K=integral_(|f|>=2^K)|f|dmu and
E^hi_K=integral_(|f|>=2^K)|f|log(e+|f|)dmu. Applying the preceding
discrete-entropy argument only to j>=K gives

    sum_(k>=1)||T_k f^hi_K||1
       <=C_T[E^hi_K+M^hi_K log_+(1/M^hi_K)].             (FTO4.2)

One way to check this is to normalize the tail masses by M^hi_K and
compare against the geometric probability on j-K+1. Its first moment
is no larger than the first moment already included in E^hi_K.

Consequently a family with uniformly bounded L1 mass and uniformly
vanishing entropy tails E^hi_K has a uniform small-increment response
tail: choose K first, then J. The statement also applies when B varies
arbitrarily throughout the family under one common sup bound.

A bound only on the TOTAL entropy is not a bound on its tails. The
argument does not silently promote such a bound to uniform convergence.
For an additional quantitative moment

    integral |f| [log(e+|f|)]^(1+delta) dmu <=D,

with delta>0, one has E^hi_K<=C D K^(-delta). Taking K proportional to
J in (FTO4.1)--(FTO4.2) gives a quantitative tail tending to zero, with
only an exponentially small low-level term and the stated entropy-tail
term (including the harmless M log(1/M) contribution).

## FTO5. Actual-law use and its exact boundary

For an actual occupation density rho with finite relative positive entropy,
take f=rho/pi. Then (FTO1.2) follows from its finite mass and
integral rho log_+(rho/pi). The entire projected causal response of
B(t,x,v,w)rho, over arbitrarily small increments, is therefore recovered
in L1 by finite increment cutoffs. This L1 limit agrees with the
distributional causal response: against a smooth compactly supported
output test, the backward free test has bounded second velocity derivatives
on the finite time window, so its centered increment is O(|w|^2).
The stable second-moment integrability and the source L1 norm then give
dominated convergence over small increments. This is an actual-source
convergence statement: it never replaces rho by the law for a truncated generator.

This observation is conditional on finite entropy of THIS actual phase
occupation. The unrestricted measurable stable kernel does not supply
that premise in the repository. In particular, the finite-shell bound
E_T(rho_N)<=C_T(1+N) from TSR5 supplies neither a uniform entropy bound
nor the entropy-tail control in FTO4 for an infinite nonlinear cascade.
Changing rho_N with N cannot be interchanged with the fixed-source
convergence proved here.

The theorem does not produce deterministic-time spatial absolute
continuity, Borel overlap, or a classical Holder estimate. Its concrete
advance is that, once the actual finite-entropy premise is available,
there is NO additional logarithmic summability obstruction from summing
all small jump shells: the common-source L log L structure pays that sum.
