# Convexity in native heights and an exact finite observation-frame debit

Date: 20 November 2026. Author: root. Status: written auxiliary theorem;
independent review pending. This is not a proof of the unrestricted target.

## 1. Question and relation to the inherited gap

The current-target rectangle of 19 November, exact source
`e0760d554a5a740c958cd6a54bbcff8a82896431`, replaces a changing Gaussian
first variation by the base-frame first variation and pays a square-root
capacity error. Its square-root bridge also has a finite concavity debit.
Here the observation is applied to inverse powers of the actual native
heights. A different homogeneous overlap makes the complete observed
functional convex in those heights. This is a finite-channel statement:
it neither constructs the original process nor changes its source law.

The independent workstream `duality_bridge` found the compatible choice
of a power-feature exponent and a separate overlap exponent. The proof
below independently reconstructs the observed convexity and records its
full latent, source-weighted margin. Its final frame inequality follows
from this convexity and data processing, with no frozen posterior test.

## 2. Exact setting

Let p>0, q>0, tau>0, with p q<=1. On two finite measure spaces
(Z_i,mu_i), let nonnegative height fields H_i be bounded. Define

    F(H)=(1+tau H)^(-p),
    Phi(a0,a1)=(a0^(-q)+a1^(-q))^(-1/q).

Phi extends continuously as zero when either argument is zero. A common
positive observation channel K(y,z), with integral K(y,z)dy=1, gives

    a_i(y)=integral K(y,z) F(H_i(z)) dmu_i(z),
    J_K(H)=integral Phi(a0(y),a1(y)) dy.

The two latent spaces and measures may be different. All fixed channels,
latent measures and heights must be the actual ones in an application;
this statement does not permit resampling coefficient labels. For the
differentiation proof assume positive observed populations, bounded
height directions and sufficient domination. Zero populations and finite
nonnegative unbounded heights follow by the limiting arguments specified
below when the displayed directional terms are integrable.

## 3. Algebra of the overlap

Write E=Phi(a0,a1) and T_i=partial_i Phi. Direct differentiation gives

    T_i=(E/a_i)^(q+1),                 0<T_i<=1,
    sum_i T_i a_i=E,
    Phi_ij=(q+1)(T_i T_j/E - delta_ij T_i/a_i).          (1)

Consequently Phi is increasing, degree-one homogeneous and concave.
For any two real directions b_i,

    -sum_ij Phi_ij b_i b_j
      =(q+1)[sum_i T_i b_i^2/a_i -(sum_i T_i b_i)^2/E]>=0. (2)

The last inequality is Cauchy--Schwarz with weights T_i a_i whose sum
is E. These formulas are exact, including all q-dependent factors.

## 4. Observed convexity with a quantitative latent margin

Consider a height segment H_i(s)=H_i+s V_i staying nonnegative. Primes
in the next formulas denote s derivatives. At each output y put

    S(y,s)=sum_i T_i integral K F''(H_i(s)) V_i^2 dmu_i.

Since

    F'^2/F'' = [p/(p+1)] F,

weighted Cauchy--Schwarz gives

    (a_i')^2/a_i <= [p/(p+1)] integral K F'' V_i^2 dmu_i. (3)

Applying (1) and (3) yields the pointwise second variation

    d^2/ds^2 Phi(a(s))
      >= theta S(y,s)+(q+1)(sum_i T_i a_i')^2/E,          (4)
    theta=(1-pq)/(p+1)>=0.

Thus J_K is jointly convex in ALL latent height variables. If pq<1,
it retains a strict fraction theta of the complete latent scalar
curvature, tested with the actual observed first variations. No bound on
the density of mu_i is used. The positive term in (4) has not been
identified with a spatial Fisher term; it is a second variation along
the stated height segment.

In particular, with m_i,h_i>=0 and V_i=m_i-h_i,

    J_K(m)-J_K(h)-DJ_K(h)[m-h]
      >= theta integral_0^1 (1-s) integral S(y,s) dy ds >=0, (5)

where the COMPLETE derivative is

    DJ_K(h)[V]
      =sum_i integral F'(h_i(z)) V_i(z) T_i,K[h](z) dmu_i(z),
    T_i,K[h](z)=integral K(y,z) partial_i Phi(a[h](y)) dy. (6)

Both the outer channel and its changing posterior are part of (6).

For finite bounded heights the proof uses ordinary differentiation and
domination. The convexity inequality extends to finite nonnegative
heights by truncation and dominated convergence because 0<=F<=1 and
0<=Phi<=min(a0,a1). A supporting-gradient version at an unbounded h
requires integrability of its displayed derivative; it is not inferred
from convexity alone. All applications below may first be made at a
finite classical stage with bounded heights.

## 5. Data processing and exact frame payment

If K_1=Q K_0 for a further common probability channel Q, concavity and
homogeneity of Phi imply

    J_K1(H)>=J_K0(H).                                    (7)

Indeed Phi of an integral of nonnegative vectors is at least the integral
of Phi, by concavity plus homogeneity; integrate the resulting inequality
over the output of Q. Its normalization preserves total mass. No
independence of colour and latent coefficients is asserted beyond the
common added channel itself.

Combining (5) and (7), for every admissible pair of height fields h,m,

    J_K1(m)-J_K1(h)
      >= DJ_K0(h)[m-h] - [J_K1(h)-J_K0(h)]
         + theta integral_0^1 (1-s) integral S_0(y,s)dy ds. (8)

Here S_0 is evaluated in the BASE channel K_0 along the height segment.
Proof: J_K1(m)>=J_K0(m); apply (5) to J_K0 and subtract J_K1(h).
This is a finite inequality. It pays the entire changing-posterior frame
by ONE exact incoming observation increment. No root capacity, square
root of a capacity, or absolute signed generator is needed in (8).

For a Gaussian of actual covariance 2C, set K_0=G_C and
K_1=G_(C+B), B>=0. The debit is exactly

    J_(C+B)(h)-J_C(h)
      =integral_0^1 integral -sum_ij Phi_ij(a_s)
                    grad a_i,s ^T B grad a_j,s dy ds,     (9)

where a_i,s=G_(C+sB)*(F(h_i)mu_i). Formula (9) follows by differentiating
the Gaussian heat parameter and integrating by parts; the integrand is
nonnegative. Singular B follows by approximation. The heat covariance
convention is explicit: there is no extra factor one-half in (9).

For binary populations a=a0+a1 and beta=a1/a, write
phi_q(beta)=Phi(1-beta,beta). Then (9)'s integrand equals

    a [-phi_q''(beta)] grad beta^T B grad beta.             (10)

Thus for B=b Q L L^T, with Q an ORIGINAL variance mark, the exact frame
price is b Q times an incoming-family Fisher integral. Its carrier is
not silently identified with the actual height bridge Fisher integral.

## 6. What is improved and what is still missing

The algebra permits p>1 (compatible with integrable power-decay history
certificates) and q<1/p (strict source curvature). The complete observed
functional is convex in the original heights even though Phi is concave
in population densities. This removes the old finite concavity debit
for a height-based entrance, at the precise cost (8).

To use (8) in the original clock rectangle, one must still establish:

1. The actual height bridge and its compensated original physical-source
   identity, with full marks, true exits and the correct Palm prior.
2. A payment or cancellation for the INCOMING Gaussian heat increment
   (9), using the same original bridge/source/Fisher terms. Positivity of
   the latter does not alone compare the two different families.
3. A strict comparison of the surviving signed history term and all
   physical faces with the same actual coarse communication component.

In particular (8) does not prove that Gaussian frame changes are free.
It exposes an exact nonnegative cost in place of a square-root-capacity
upper certificate. The next test is a one-mark comparison between (9)
and the complete actual source-plus-diffusion action, first for a bounded
Gaussian-tilted endpoint row and then for its genuine native law.
