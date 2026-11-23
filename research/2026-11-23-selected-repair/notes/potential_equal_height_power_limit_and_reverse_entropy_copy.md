# Equal-height high powers: the complete scalar limit and reverse-entropy copy

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **PRL37**.
Status: proved fixed-prior, fixed-covariance scalar asymptotic and literal
capped-copy asymptotic. No uniform all-physical-mark comparison or native
current theorem is asserted.

## 1. Exact setting and sources

Read PCD37, `challenge_paired_power_curvature_dual_and_central_face.md`,
exact `2e21ffa379a03cbac562fd8ce7ea21861bb73f5a`, and the complete IPF35
source and audit recorded there. Read IPJ37,
`repair_intermediate_power_actual_law_and_jensen_gap_clock.md`, exact
`dbab1a19e0c740898338632ca84c38be0a37c33e`, and FPG37,
`challenge_flat_curvature_power_sinusoid_and_literal_copy.md`, exact
`e082cd2a3941d27a033c6dfeb50d78e773bfd0e1`.

At this ONE frozen time let mu=mu_0+mu_1 be a finite compactly supported
phase prior, with both color masses m_i>0 and M=m_0+m_1. The supports are
disjoint physical color carriers. At each occupied source the own cap
feature is the same fixed u in (0,1), and the other is zero. This is a
declared equal-height slice, not a claim about all native histories.

Fix r>1, c>r, ell=c-r, and

    k=r+ell/p,       0<p<1/2,       p down 0.

Use one positive full phase Gaussian K=K_Gamma, and one fixed physical
mark map L. Write

    P=K*mu,      a_i=K*mu_i,      zeta_i=a_i/P,
    zeta_0+zeta_1=1,
    a(z)=K^*[log(zeta_0 zeta_1)](z),
    b_i(z)=K^*[1/zeta_i](z).                         (R1)

The symbol a(z) in R1 is a backprojection and is NOT the ellipticity
lower endpoint. Every posterior in R1 is the actual Gaussian posterior
of the displayed prior. The reciprocal backprojection is finite on
compact source sets: positive color masses and compact supports give
at most exponential-linear likelihood-ratio growth in whitened output
coordinates, which is integrable against each source Gaussian.

The exact IPF value and its covariance-independent baseline are

    N_p(K)=u^c int P(y)[zeta_0(y)^p+zeta_1(y)^p]dy,
    U_c=u^c M.                                          (R2)

## 2. The old Euler tests have a uniform compact-set expansion

After factoring out the common u^(c-r), PCD's base and own-color
tests are

    A_p(z)=(1-p)K^*(zeta_0^p+zeta_1^p)(z),
    B_(p,i)(z)=p K^*(zeta_i^(p-1))(z).

Gaussian domination of all fixed logarithmic moments proves

    A_p(z)=2+p[a(z)-2]+O(p^2),
    B_(p,i)(z)=p b_i(z)+O(p^2),
    r A_p+k B_(p,i) -> 2r+ell b_i(z).                 (R3)

The expansions are uniform on fixed compact source/mark sets and on
a compact positive covariance band. No rare posterior is replaced by
a free parameter or discarded. A finite-annulus version follows by
integrating these uniform expansions on that annulus. An all-physical-
mark limit is a separate issue addressed in section 7.

## 3. Explicit limit of ALL paired-curvature dual branches

At the fixed active source/color, abbreviate

    b=b_i(z), b_+=b_i(z+Lw), b_-=b_i(z-Lw),
    g=sqrt(b_+ b_-),       eta=delta/q in (0,1],
    lambda=eta[b+2r/ell].                              (R4)

Let m_p(z,w) be the exact PCD scalar minimum, after factoring out
u^(c-r), over its two shared receivers in [0,U], U=1/u>1. Thus
the original source-completed paired current is bounded below by
q u^c m_p/2. The full source penalty eta and its absolute paired
curvature remain in this definition.

Define, with the continuous value at s=0,

    H_(b,lambda)(g)
       =max_(s in [(b-lambda)_+,b+lambda])
                         {s[1+log(g/s)]-b}.                       (R5)

Then the exact small-p limit is

    lim_(p down 0) m_p(z,w)/p
       =delta_(Lw)^2 a(z)+2 H_(b,lambda)(g).            (R6)

The optimizer is s_*=clip(g,[(b-lambda)_+,b+lambda]). Consequently

    H=g-b,                          b-lambda<=g<=b+lambda;
    H=-lambda+(b-lambda)log[g/(b-lambda)],
                                    0<g<b-lambda;
    H= lambda+(b+lambda)log[g/(b+lambda)],
                                    g>b+lambda.                  (R7)

The lower branch is absent when lambda>=b. Formula R7 includes the
two mean-changing branches, not only the central geometric mean.

### Proof of R6

Use PCD's exact capped conjugate dual. A maximizing multiplier cannot
stay below both receiving derivatives at receiver one: there both
receivers are below one, so the dual derivative is positive, unless
the upper endpoint is reached. The upper endpoint and both of those
receiving derivatives converge to numbers strictly above 2r. Thus,
for this fixed source/mark, every maximizing multiplier can be confined
to a compact interval strictly above 2r for all small p.

Write the multiplier as 2r+ell s. On this interval the inverse
receiving derivative satisfies, uniformly,

    receiver_+ =1+(p/ell)log(s/b_+)+o(p),
    receiver_- =1+(p/ell)log(s/b_-)+o(p).              (R8)

The cap U>1 is inactive for these minimizers. Substitution into the
two conjugates gives the uniform dual expansion

    p{delta_(Lw)^2 a(z)
           +2s[1+log(g/s)]-2b}+o(p).

The allowed multiplier interval becomes
[b-lambda,b+lambda] in the s coordinate; only s>0 can maximize.
The positive maximizer of R5 stays away from zero for the fixed
positive b,g. This proves R6 and the clipping formula.

Equivalently set the receiving ratios to 1+p x_+/ell and
1+p x_-/ell. The limiting two-variable expression is

    delta^2 a+b_+ exp(x_+)+b_- exp(x_-)-2b
              -b(x_++x_-)+lambda|x_++x_-|.

At fixed mean x_++x_-=2m, minimizing the difference gives
2g exp(m). Minimizing in m yields the same R5--R7. This second
derivation also displays the retained paired-curvature penalty.

If u=1, the receiver cap is active and this unrestricted x limit
need not be an equality. Relaxing that cap still gives the displayed
scalar lower comparison. No uniform native limit with u tending to
one jointly with p is claimed by the equality in R6.

## 4. A precise Hellinger and scalar-entropy decomposition

For positive s,g put D(s||g)=s log(s/g)-s+g. R5 gives

    g-b-H_(b,lambda)(g)=D(s_*||g)>=0.

Therefore R6 can also be written

    delta^2[a+b_i](z)
      -[sqrt(b_+)-sqrt(b_-)]^2-2D(s_*||g).            (R9)

The first term is the frozen-height order-p receiving current.
The second is the loss from adjusting the paired difference of
the true receivers. The third is the ADDITIONAL mean-changing
loss. It vanishes exactly on the allowed central face. Increasing
the actual eta widens the allowed dual interval and reduces this
last loss. It may not be set to zero on all marks.

The actual posterior imposes useful exact normalizations:

    int b_i(z)mu_i(dz)=M,       i=0,1;
    int a(z)mu(dz)=int P log(zeta_0 zeta_1).           (R10)

These follow by Fubini, using a_i=K*mu_i. In particular b_i is not
an independently chosen source weight, and its two own-cohort means
are constrained even when pointwise reciprocal posteriors are large.

## 5. The literal full capped copy has an exact reverse-entropy limit

Define

    A(K)=int P log(zeta_0 zeta_1).

If p_i=a_i/m_i and p_base=P/M are normalized output densities, then

    A(K)=M log(m_0m_1/M^2)
                 -M sum_i KL(p_base||p_i).                       (R11)

Direct expansion of R2 yields

    N_p(K)=u^c[2M+p A(K)+O(p^2)].                    (R12)

Now use the ACTUAL receiving Gaussian covariance
Gamma_s=Gamma+2(s wedge B)LL^T for a fixed finite cap B>0. For the
full variance Levy measure nu_beta(ds)=C_beta s^(-1-beta)ds,
beta=sigma/2<1, and fixed intensity c_obs, let Copy N_p be the
optimized new value minus old value integrated over that measure.
Then

    lim_(p down 0) Copy N_p/(p u^c)
      =c_obs int_0^infinity
                [A(K_(Gamma_s))-A(K_Gamma)]nu_beta(ds).          (R13)

This is the whole literal copy, with the changed optimum included.
There is no additional adaptation term to append. Since U_c has
no covariance dependence, the copy of Z=N-U_c is exactly the same.
Its physical baseline derivative is a different term and remains
subject to IPJ's actual all-mark/source ledger.

To justify the infinite variance integral in R13, differentiate the
output arrays with respect to the uncapped added variance on [0,B].
Gaussian derivative bounds and compact source support imply uniform
integrability of the resulting polynomial-noise factors times the
first two log-posterior moments. Differentiating the Taylor remainder
in R12 consequently bounds the copy remainder by

    C p^2 min(s wedge B,1).

This is integrable against the full nu_beta. The estimate retains
both arbitrarily small marks and the atom generated by the literal
cap. A uniform pointwise O(p^2) value remainder alone would not have
justified that small-variance passage.

## 6. Gaussian differentiation makes the copy target explicit

For the uncapped covariance path Gamma_b=Gamma+2bLL^T write P_b and
zeta_(i,b) for its ACTUAL output arrays. Gaussian integration by
parts gives

    d A(K_(Gamma_b))/db
          =sum_i int P_b |L^T grad log zeta_(i,b)|^2dy>=0.       (R14)

For example, differentiate int P log(a_0a_1/P^2), use the same
directional heat equation for all three arrays, and integrate their
cross terms by parts. They combine exactly into the two squares
in R14. Compact input support controls the Gaussian boundary terms.

Thus R13 is also

    c_obs (C_beta/beta) int_0^B b^(-beta)
           sum_i int P_b |L^T grad log zeta_(i,b)|^2dy db.       (R15)

This representation includes the cap tail: nu_beta((b,infinity))
is the displayed coefficient on 0<b<B. It is not the uncapped
frozen-decision reserve. The post-copy posterior appears at its
actual receiving covariance.

## 7. What the calculation leaves open

R6 is uniform on a fixed physical annulus, not over all physical
marks. Reciprocal backprojections can grow exponentially in a
receiving source displacement, while their finite-p capped minima
change branch at p-dependent marks. Passing p down to zero inside
the full stable receiving integral requires a new tail argument;
the legitimate full variance-copy passage in R13 does not supply it.

Nor does this note transfer an equal-height calculation to the
general native field, or a fixed-prior asymptotic to separately
optimized histories. A simultaneously shrinking covariance of size
p, as in the proposed c_obs of order p^(sigma/2), is not a compact
positive covariance band and is not covered by R3 or R12 as stated.
The current comparison that would be useful
is between the full, source-completed stable version of R9 and the
coherent covariance integral R15, retaining all mean-changing loss,
the actual baseline ledger and the same chosen physical row.

The completed new interface is explicit: the central geometric
mean, its exact off-central entropy cost, and the whole-copy
reverse-entropy dissipation are now in matched actual-posterior
variables. Their required global comparison is not asserted.
