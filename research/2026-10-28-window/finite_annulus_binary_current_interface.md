# The finite-annulus posterior current and its binary limit

Date: 2026-10-28. Author: `/root/mixed_current`, following the final
exact-current proposal of `/root` and a tightness clarification from
`/root/label_rigidity`. Status: exact algebra and a finite-cutoff limit;
no unrestricted current estimate or target resolution is claimed.

## BCI1. Exact identity with the original latent coefficient

Fix an actual latent law, a bounded random variable F, and an observation
O with density p(o). A physical-time coordinate may be observed exactly;
all following formulas are then applied on each time section and integrated
in time. Let k(w) be the ORIGINAL latent predictable coefficient, with
lambda<=k(w)<=Lambda. Its conditional expectation is

    a(o,w)=E[k(w)|O=o],
    m(o)=E[F|O=o],
    c_F(o,w)=Cov(F,k(w)|O=o).

Let ell(w)=(0,w) be the velocity observation shift (or any specified
bounded linear receiving shift), delta_w m(o)=m(o+ell(w))-m(o), and
U_F(o)=2F m(o)-m(o)^2. On any finite receiving annulus A, define the
frozen-label reveal current by

    T_A(F)=int_A E[k(w)(U_F(O+ell(w))-U_F(O))] nu(dw).

Then exactly

    T_A(F)=int_A int p(o)
       [2c_F(o,w) delta_w m(o)-a(o,w)(delta_w m(o))^2]
       do nu(dw).                                      (BCI1)

Indeed the increment inside the expectation is
2(F-m(O))delta_w m(O)-(delta_w m(O))^2. Conditional expectation at
the UNSHIFTED observation gives (BCI1). There is no shifted density or
shifted kernel hidden in this identity. It concerns this specified
current, not every term of an evolving entropy balance.

For binary I, put pi=E[I|O], c_I=Cov(I,k|O). The exact binary current
has the same formula with (m,c_F) replaced by (pi,c_I). Its first term
is a between-color coefficient covariance, absent from a within-color
constant-label band decomposition.

## BCI2. Convergence to the binary current at fixed cutoffs

Consider a sequence of actual priors with F_n=I_n+e_n, I_n binary,
|F_n|<=M, and E|e_n|->0, where this expectation may include a finite
physical-time interval. Use the SAME latent k_n for F_n and I_n.
Assume the priors are uniformly tight, and observations are additive
convolutions with kernels g_h, h in a fixed compact interval
[epsilon,H], epsilon>0. Assume g_h are jointly continuous and strictly
positive, uniformly bounded, and their probability laws uniformly tight.
These hypotheses are explicit; no global relative translation bound
for g_h is required. Then, for a fixed finite annulus A,

    T_A(F_n)-T_A(I_n) -> 0                              (BCI2)

uniformly in h. The same conclusion holds with time integration when
only integrated tightness and integrated E|e_n| convergence are known.

Proof. Write r=E[e|O] and c_e=Cov(e,k|O). Conditional contraction gives
int p|r|<=E|e| and int p|c_e|<=2Lambda E|e| for each w. All posterior
means are bounded. Expanding (BCI1) therefore bounds the difference by
a constant times

    nu(A) E|e| + int_A int p(o)|r(o+ell(w))| do nu(dw).

To make the second term small, first restrict o to a large compact set.
Uniform tightness controls its complement, since r is bounded. Choose a
compact latent set K with prior mass at least 1/2. Strict positive
continuity of g_h gives a uniform positive lower bound for p(o+ell(w))
on this compact observation/shift set. Its numerator satisfies

    |(e rho)*g_h(o+ell(w))| <= sup_h ||g_h||_infinity E|e|.

Thus the compact contribution tends to zero; then enlarge the compact
set. With only time-integrated tightness, discard the times when
rho_t(K)<1/2. Their measure is at most 2 int rho_t(K^c)dt. On the
remaining times the same denominator bound and the integrated numerator
bound apply. This proves (BCI2), without assuming a pointwise uniform
lower density at every physical time.

## BCI3. Exact limitation

On actual near-binary sharp-profile sequences, this lemma reduces every
fixed-smoothing, finite-annulus current of the stated form to the exact
binary between-color current, provided the displayed tightness and
kernel hypotheses hold. It supplies no uniform estimate as epsilon
decreases or the annulus approaches the infinite-activity origin.
The binary current need not vanish by algebra alone. In particular,
the IPB within-tag posterior bands are identically zero for F=I under
each conditioned tag, while c_I and delta pi in (BCI1) can remain
nonzero. A bridge from IPB to the full actual current must therefore
pay this between-tag term, rather than merely telescope the within-tag
bands. No actual failure law or counterexample to the classical target
is constructed here.
