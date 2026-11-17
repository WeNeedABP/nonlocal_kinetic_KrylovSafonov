# Actual recent-to-product current transfer in the periodic joint-copy frame

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **JRT26**, version 1.
Status: complete auxiliary candidate; independent audit required.
The literal old-parent source remains unestimated.

This pays the COMPLETE actual physical-plus-copy current of the seeded
recent population in JCF's frame. The coefficient q stays on its actual
sender throughout. Only unweighted matrix output densities are compared
with the literal product source; no q-weighted total-variation comparison
is claimed.

## 1. Exact scope and inherited actual-law inputs

Use the same normalized original birth fiber, immutable color I,
ordinary natural parent mu_c, seeded recent law nu_(h,c), and literal
source B_c as in NLA/HVR/BSC/JHT:

    partial_c nu_i=A_c^*nu_i+h^(-1)(B_i-nu_i),
    B_i(dx,dv)=m_i(c,dx)eta(v)dv,
    m_i(c)=(pi_x)#mu_(i,c),    nu_(h,0)=mu_0=B_0.

Time zero here is the same fiber's initial product birth, not a new
reset or an altered actual process. The ordinary and recent laws
continue by the same actual natural row Q=q g(v+w)/g(v). All marks
and exits are retained. Fixed finite time horizons are understood.

We use the inherited uniform ordinary natural first velocity moment,
and hence the actual same-path estimate

    E_mu|X_c-X_(c-u)|<=C u.                              (JRT1)

We also require a fixed total-color phase box of positive mass for both
nu_(h,c) and B_c on the strip under consideration. These are the actual
phase-box inputs used by JHT/JMK. The total box mass, not any normalized
rare color, enters the constants. In the normalized compact initial
product setting, uniform natural first moments of X,V also give such
a total box by Markov's inequality. No claim about arbitrarily
renormalized small history subfibers is made.

Write m=d+sigma, alpha=1+1/sigma and a_tau=tau^alpha. Use the SAME
independent copy and joint feature

    S_tau^cp,    W_tau^cp=int_0^tau r dS_r^cp,
    Psi=psi(V+S_tau^cp),    |Psi|=1,
    O=(X+tau V+W_tau^cp) modulo 2R Z^d,
    R>=1,    0<tau<=1,    0<h<=1.

The original observed birth record is unchanged. R is fixed along each
physical/copy characteristic c=L-tau. Let M_i,N_i be the matrix output
densities of nu_i,B_i, respectively, and W,Z their OWN symmetric Bayes
predictors. Their integrated optimized risks are r_nu and r_B.

## 2. Pointwise matrix BSC estimate with output derivatives

JMK's joint matrix kernel on the torus is

    H_tau^R(v,z)=E[G(v+S_tau^cp); W_tau^cp modulo 2R in dz]/dz.

Its finite trigonometric expansion in v and exact characteristic
function imply the mixed absolute bounds

    ||D_v^ell D_z^j H_tau^R||_infinity
                       <=C_(ell,j) a_tau^(-d-j)         (JRT2)

for every fixed ell,j. Differentiating in v only multiplies a finite
set of Fourier coefficients by bounded frequencies. The constants are
uniform in R>=1. These are absolute bounds, not relative scores.

Fix a source age u<=tau and terminal actual time c. During the actual
short continuation r in [c-u,c], use the time-dependent matrix test

    F_r(x,v)=D_y^j H_tau^R(v,y-x-b_r v),
    b_r=c+tau-r in [tau,tau+u].                         (JRT3)

The explicit r derivative and physical transport v dot grad_x cancel
exactly. Let L=b_r/a_tau, so 1<=L<=2tau^(-1/sigma). JRT2 gives

    ||delta_w^2 F_r||<=C a_tau^(-d-j)min(1,L^2|w|^2),
    ||F_r(v+w)-F_r(v-w)||
                     <=C a_tau^(-d-j)min(1,L|w|).

For |w|<=1, the natural even part is uniformly bounded and its odd part
is O(|w|). In particular the latter contribution is bounded by the same
min(1,L^2|w|^2), since
|w|min(1,L|w|)<=min(1,L^2|w|^2). The stable radial integral of this
minimum is at most C L^sigma. The COMPLETE large natural rate is
uniformly finite. Thus

    ||L_Q F_r||_infinity<=C a_tau^(-d-j)/tau.            (JRT4)

Dynkin's formula on the same actual short leg gives the difference
between its joint-copy output and the free focal output of its product
birth at most C u a_tau^(-d-j)/tau, pointwise in y, at derivative order j.
No derivative of q, transition density, or alternative semigroup is used.

For clarity, the remaining BSC comparison is also recorded. For a true
product receiver at focal length b, its free matrix kernel is

    F_(b,tau)(z)=E_copy periodize[
       b^(-d)eta((z-W_tau^cp)/b)
       G((z-W_tau^cp)/b+S_tau^cp)].                      (JRT5)

Uniformly in the fixed copy variables, derivatives of eta(v)G(v+s)
of every fixed order are bounded by C eta(v). Differentiation in b
also has a factor 1+|v|. The tails remain summable in the periodization
because 2m-1>d (equivalently d+2sigma>1). For R>=1 and
tau<=b<=2tau<=2 this gives

    ||D_z^j F_(b,tau)||_infinity<=C b^(-d-j),
    ||partial_b D_z^j F_(b,tau)||_infinity
                                       <=C b^(-d-j-1). (JRT6)

Changing b=tau+u to tau therefore costs C u tau^(-d-j-1).
Changing the source parent m_i(c-u) to m_i(c) costs the same amount
by JRT1 and the first output derivative in JRT6, coupled along the
actual ordinary path with its unchanged color. This is bounded by
C u a_tau^(-d-j)/tau.

For u>tau, the uniform output bound C a_tau^(-d-j) gives the coarse
estimate. The initial seed is covered by the same argument because
mu_0=B_0. The actual exponentially weighted recent age, including its
seed atom, has mean at most h. Therefore, for j=0,1,2,

    BOX:
    sum_i ||D_y^j(M_i-N_i)||_infinity
                    <=C (h/tau)a_tau^(-d-j).            (JRT7)

Both colors are summed with their original masses. This proves the
needed weighted matrix counterpart of BSC directly in the joint frame.
On the torus of volume (2R)^d it also gives

    Delta_1:=sum_i int||M_i-N_i||_tr
                <=C h R^d tau^(-kappa_0-1),
    kappa_j=alpha(d+j).                                (JRT8)

Finite matrix dimension is included in C.

## 3. Global periodic refit from the actual recent law to its source

Let b_*=4m+2-d and use JMK's fixed total phase-box floors

    M,N>=c tau^(b_*)<R>^(-4m)I_n.

Define

    u0=b_*+kappa_0,
    u1=2b_*+kappa_0+kappa_1,
    u2=3b_*+kappa_0+2kappa_1.

Subtract MW+WM=2M_1 and NZ+ZN=2N_1. For E=W-Z, the exact equation is

    ME+EM=2(M_1-N_1)-(M-N)Z-Z(M-N).                    (JRT9)

JRT7 and the differentiated Sylvester equation give, successively,

    ||E||_infinity<=C h tau^(-u0-1)<R>^(4m),
    ||DE||_infinity<=C h tau^(-u1-1)<R>^(8m),
    ||D^2E||_infinity<=C h tau^(-u2-1)<R>^(12m).        (JRT10)

For example ||DZ||<=C tau^(-b_*-kappa_1)<R>^(4m), and
||D^2Z||<=C tau^(-2b_*-2kappa_1)<R>^(8m); the second-order term
(M-N)D^2Z in JRT9 has precisely the displayed dominant exponent after
inverting the Sylvester map. All other derivative terms have smaller
powers. This is the JMK refit calculation with effective error h/tau,
not an assertion of a q-weighted density comparison.

Put

    K_Z=C tau^(-2b_*-2kappa_1)<R>^(8m),
    K_E=C h tau^(-u2-1)<R>^(12m).

For the covariant paired increment S_w F=(Delta_w F+Delta_(-w)F)/2,
bounded derivatives of the rotations and Taylor's formula give

    ||S_w Z||_infinity<=K_Z |w|^2,
    ||S_w E||_infinity<=K_E |w|^2,    |w|<=1.           (JRT11)

The smaller constant/first-derivative terms are covered by these
powers for tau<=1 and R>=1.

## 4. Transfer the curvature metric, leaving q on its actual sender

JCF/PCM's exact product eta-reweighting remains valid on this torus.
For Z, the source's OWN predictor, it gives

    Tr[(S_w Z)N(S_w Z)]<=C |w|^4 r_B(y).                (JRT12)

The risk itself is Lipschitz under a change of matrix densities, since
the loss matrices of a symmetric contraction have operator norm <=1:

    |r_nu-r_B|<=Delta_1.                               (JRT13)

For each small w, keep the actual row q(c,X,V,w) in the recent-law
paired current. Boundedness q<=Lambda and Cauchy--Schwarz under that
SAME latent law give

    |E_nu q e_I dot S_w Z Psi|
       <=Lambda sqrt(r_nu)
              [int Tr((S_w Z)M(S_w Z))]^(1/2).

Only the unweighted metric M in this last expression is compared:

    int Tr((S_w Z)M(S_w Z))
       <=C |w|^4 r_B+K_Z^2|w|^4 Delta_1.

Using JRT13 and Young's inequality therefore bounds this part by

    C |w|^2 [r_nu+(1+K_Z^2)Delta_1].                  (JRT14)

For the refit part, |Psi|=1 and total mass one give

    |E_nu q e_I dot S_w E Psi|
       <=Lambda K_E |w|^2 sqrt(r_nu)
       <=C |w|^2[r_nu+K_E^2].                          (JRT15)

This calculation never moves q from nu to B, never conditions on a
rare color, and never discards the original even-row pairing.

## 5. Complete actual physical-plus-copy estimate

Choose the fixed A0 as in JCF so that

    gamma=2^(m/2)A0/lambda<=1/4.

At the actual current predictor W, the all-mark copy domination is
C_cov<=gamma D_Q. Full physical tails and the small ground correction
are paid exactly as in PCM/JCF. Their paired-current bound is

    H_Q^nu(W)+C_cov^nu(W)
       <=C r_nu+2 E_nu int_(|w|<=1)q e_I dot S_w W Psi nu(dw)
                    -(1/2-gamma)D_Q^nu(W).

Insert JRT14--15 and integrate |w|^2 against the complete small stable
measure. The result, with its explicit two error types, is

    BOX:
    H_Q^nu(W)+C_cov^nu(W)
       <=C r_nu-(1/4)D_Q^nu(W)
         +C h tau^(-A)<R>^(16m+d)
         +C h^2 tau^(-B)<R>^(24m),                    (JRT16)

    A=4b_*+kappa_0+4kappa_1+1,
    B=2u2+2=6b_*+2kappa_0+4kappa_1+2.

Since B>A and 24m>16m+d, a convenient deliberately coarser form is

    H_Q^nu(W)+C_cov^nu(W)
       <=C r_nu-(1/4)D_Q^nu(W)
                    +C h tau^(-B)<R>^(24m).           (JRT17)

Here h^2<=h was used. Constants are structural on the declared native
strip. Every physical mark remains in D_Q, including the entire tail.
The row may depend arbitrarily on the actual x,v,c,w within the
original bounds/evenness and the inherited actual-law hypotheses.

## 6. The exact remaining source, and admissible composition

The immutable ledger is still

    r_nu'=H_Q^nu(W)+C_cov^nu(W)+S_I,
    S_I=h^(-1)[r_nu-E_(B,copy)|(I I_n-W(O))Psi|^2].

Thus JRT17 yields

    r_nu'<=C r_nu-(1/4)D_Q^nu(W)+S_I
                         +C h tau^(-B)<R>^(24m).       (JRT18)

The source remains at its literal old parent, receiver and CURRENT
predictor. JRT18 does not give its sign, discard its refit term, or
replace it by a different source. It is therefore a current estimate,
not a communication theorem.

If a native fidelity parameter delta tends to zero, the current error
vanishes, for example, under h=delta^b, tau_min=delta^c,
R=delta^(-r), provided b>B c+24m r. These inequalities must be combined
with JHT's independent counted harmonic-to-immutable error constraints,
the native fine/coarse faces and all fixed parameter choices. Positive
room is available by first taking c,r small and then choosing 0<b<1;
the exact composite schedule belongs in the native companion. This
note does not infer a source estimate merely from that parameter room.

## 7. Provenance

- BSC v2, `../../2026-11-10-transport/notes/ballistic_recent_source_cancellation_and_full_mixture_current.md`,
  `88882729ae4723847f06e644d59d3a4c33dbae9e`, supplies the inherited
  seeded actual short-leg/parent/free-focal comparison. Section 2 above
  reconstructs the required matrix pointwise derivative version.
- NLA, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, and HVR,
  `39f5d7e13dbbb32466bbae912a7c1c5a05834c14`, specify the same actual
  natural law, counts, seed and source.
- RPI, `../../2026-11-13-continuation/notes/product_posterior_scores_and_actual_pure_recent_current.md`,
  `c97e547dc218923932421673fae4909986dfd7c8`, already proves the scalar
  product/recent-current mechanism. This note is the stated joint-frame
  matrix transfer, not discovery of that scalar source principle.
- JCF26 v1, `64d15cf226b12ea10331715bfab5b208c74e2a50`;
  JMK26 v1, `f3a922b215c404ab35fd4a441ea00b07f0941200`;
  PCM26 v1, `6f44c45064f1987cbf41b9b9d4767a5a182c7515`.
- JHT26 v1, `native_periodic_joint_copy_harmonic_transfer.md`,
  `b0d3a6e7d08d43fe584918e04dc8abcc7404597f`, is the separate
  harmonic-to-immutable transfer. Its original sample schedule is not
  silently asserted to pay JRT's additional powers.
