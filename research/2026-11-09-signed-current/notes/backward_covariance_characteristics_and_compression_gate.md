# Backward covariance characteristics retain a compression gate

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: BCA.
Status: **exact characteristic/Jacobian identities and a frozen
Gaussian diagnostic; no native covariance closure or no-go theorem**.

CDF's zero normal flux at a pure-velocity covariance does not prevent
a backward characteristic from entering the positive covariance cone.
It does prevent a naive boundary-flux argument. The characteristic
does enter, but the conservation equation transports E times its
covariance-flow Jacobian. The positive SLP remainder alone does not
give a pointwise bound for the missing compression term.

## 1. Backward entrance is possible and quantitative

Use exactly CDF's convention and conditional equation

    (partial_t+F(Theta).grad_Theta)E
          =(1/2)Div_(Theta_vv)L+S,
    A=L/E,       ell_* I<=A<=L_* I,
    F(Theta)=B Theta+Theta B^T,
    B=[[0,I],[0,0]].                                  (BCA1)

Fix a terminal physical time t_* and a positive vertical half
covariance C. The backward covariance equation is

    dot Theta_s=-F(Theta_s)
          +(1/2)iota_v A(t_*-s,Theta_s)iota_v^T,
    Theta_0=diag(0,C).                                (BCA2)

Its variation-of-constants identity is

    Theta_s=e^(-Bs)diag(0,C)e^(-B^T s)
       +(1/2)int_0^s e^(-B(s-r))iota_v
           A(t_*-r,Theta_r)iota_v^T e^(-B^T(s-r))dr.  (BCA3)

Let

    G_s=int_0^s [[r^2 I,-r I],[-r I,I]]dr
        =[[s^3 I/3,-s^2 I/2],[-s^2 I/2,s I]].

Then the exact matrix bounds are

    e^(-Bs)diag(0,C)e^(-B^T s)+(ell_*/2)G_s
       <=Theta_s
       <=e^(-Bs)diag(0,C)e^(-B^T s)+(L_*/2)G_s.       (BCA4)

The lower Gramian is positive definite for every s>0. Thus every
such solution immediately enters the positive cone. Under the
finite-floor smoothness used in CDF, existence from the rank face
can also be obtained by starting at `diag(delta I,C)`, using BCA4
and the bounded right side, and taking a compact limit as delta
decreases to zero. On each strip `s>=epsilon>0` the uniform
positive lower bound makes passage through A legitimate. Uniqueness
at the rank face is not needed or asserted when A has no specified
extension there.

In scalar dimension with C>0 and constant `A=2k`,

    a=Cs^2+ks^3/3,
    b=-Cs-ks^2/2,
    c=C+ks,
    det Theta=Cks^3/3+k^2s^4/12>0.                  (BCA5)

This is the direct backward counterpart of CDF's forward outflow
calculation. There is no contradiction: the pure-velocity face is
a grazing higher-codimension starting set.

## 2. What the characteristic actually transports

Put

    W_s(Theta)=-F(Theta)+(1/2)iota_v A(t_*-s,Theta)iota_v^T.

The Frobenius covariance-coordinate divergence is

    Div_Theta W_s=(1/2)Div_(Theta_vv)A.                (BCA6)

Along any positive-floor characteristic,

    d_s E(t_*-s,Theta_s)
       =-S(t_*-s,Theta_s)
           -(1/2)E Div_(Theta_vv)A(t_*-s,Theta_s).   (BCA7)

The derivative of A is not absent because A is bounded. Let J_s
be the Jacobian of the full covariance flow, with any positive
initial floor s=delta and `J_delta=1`. Liouville's identity gives

    dot J_s/J_s=(1/2)Div_(Theta_vv)A,
    d_s(E J_s)=-S J_s.                              (BCA8)

For example, if the COMPLETE retained remainder satisfies
`S>=-C E`, then

    E(t_*-s,Theta_s)
       <=e^(C(s-delta)) E(t_*-delta,Theta_delta)/J_s. (BCA9)

A uniform lower bound for J_s, or an equivalent estimate paying
its compression with the full positive remainder, would turn a
paid fine trace into a useful characteristic bound. Bounded
ellipticity alone supplies BCA4, not that Jacobian lower bound.
Nor does an averaged native fine trace automatically become a
pointwise-in-t_* trace; any integration in t_* still needs its
actual change of variables and endpoint conventions.

Following a moving material covariance domain removes its lateral
flux by construction, but its volume has the same Jacobian. A
domain supported only on pure-velocity covariances has dimension
`d(d+1)/2`, whereas `Sym(2d)` has dimension `d(2d+1)`. Its
codimension is at least two. Normal flux through this set is zero
in CDF's PSD normal cone. Varying C with physical time only moves
inside that face and gives no new normal velocity. A shrinking
tube or a rescaled boundary measure is a possible different
argument, but its normalization and trace require proof; they
do not follow from the vanishing first-order normal flux.

Already in BCA5,

    (Theta_s^(-1))_vv~3/(k s) as s decreases to zero. (BCA10)

Thus the usual Gaussian-score scale can be critical even though
the original vertical covariance C is fixed. This is a geometric
observation, not an asserted universal estimate for Div A.

## 3. Positive SLP terms do not pointwise pay compression

The following exact Gaussian construction tests a proposed
pointwise inequality such as

    S+(E/2)Div_(Theta_vv)A>=-C E,                    (BCA11)

with C depending only on fixed ellipticity and exponents. It
already fails for scalar velocity heat and bounded common labels.
This is a frozen auxiliary diagnostic, not a kinetic target
counterexample or a statement about a whole native characteristic.

Let g_c denote the centered one-dimensional Gaussian of variance
2c. Fix `0<p<1`, positive tag weights pi_0,pi_1, and positive
exponents with sum p. Choose `m>a>0` and `0<epsilon<1/2`.
For each large k set

    mu_k(v)=g_1(v)[1+epsilon cos(kv)]/Z_k,
    q_k(v)=m-a cos(kv),
    P=mu_k*g_c,       N=(q_k mu_k)*g_c,
    P_i=pi_i P,       N_i=pi_i N,
    c=k^(-2).                                       (BCA12)

Here `m-a<=N/P<=m+a` at EVERY covariance. The same latent
coefficient is attached to both colors. Let

    E=const int P^p,
    L=p const int P^(p-1)N,
    A=L/E,
    J_phys=p const int P^(p-1)N''.

All functions are smooth with Gaussian decay, so every integration
and covariance derivative is classical. SLP's identity is exact:

    J_phys=(1/2)partial_c L+S,
    S=(1/2)T_3,
    S+(E/2)partial_c A
             =J_phys-(A/2)partial_c E.              (BCA13)

The Gaussian convolution formulas are elementary:

    (g_1 e^(ikv))*g_c
       =g_(1+c) exp[-ck^2/(1+c)] exp[ikv/(1+c)],

    P=g_(1+c)[1+epsilon d_1 cos(theta)]/Z_k,
    N=g_(1+c)[m-a epsilon/2
        +(m epsilon-a)d_1 cos(theta)
        -(a epsilon/2)d_4 cos(2theta)]/Z_k,
    theta=kv/(1+c),
    d_1=exp[-ck^2/(1+c)], d_4=exp[-4ck^2/(1+c)].    (BCA14)

Expand in fixed small epsilon, then average the rapidly oscillating
periodic factors against the Gaussian envelope. Derivatives of
that envelope contribute at most O(k)+O(1). The second derivative
of the leading oscillation in N, multiplied by the linear
oscillation in `P^(p-1)`, gives

    J_phys/E
       =-(1/2)p(1-p)a epsilon e^(-2)k^2
                       +O(epsilon^2 k^2)+O(k)+O(1). (BCA15)

For clarity, its coefficient is
`p (p-1) a epsilon d_1^2 mean(cos^2 theta)`; hence the
minus sign in BCA15. The estimates are uniform for epsilon in a
fixed sufficiently small interval. They can also be obtained by
the absolutely convergent power series of
`(1+epsilon d_1 cos(theta))^(p-1)` and Gaussian Fourier
integration. There is no numerical asymptotic assumption.

Since the two color scores are equal, SLP's third form reduces to

    T_3=const p(1-p)(2-p)
                   int P^p (N/P)|partial_v log P|^2.

Consequently

    0<=T_3/E<=C[1+epsilon^2 k^2],
    0<=partial_c E/E<=C[1+epsilon^2 k^2],
    p(m-a)<=A<=p(m+a).                             (BCA16)

Choose epsilon small depending only on the displayed fixed
parameters, and then let k increase. Equations BCA13--16 show

    [S+(E/2)partial_c A]/E<=-c_* epsilon k^2

for all sufficiently large k. Thus BCA11 cannot follow from the
ellipticity bounds and SLP's nonnegative T_3 alone. If desired,
choose p additionally in SLP's positive range
`p<2(m-a)/(3(m+a))`; the same calculation applies.

## 4. The same pointwise scale occurs near a pure-velocity entrance

This subsection places the diagnostic at covariance matrices of
the kinetic size in BCA4; it does not assert that the resulting
different data sets form one characteristic. In scalar phase use
BCA5 with `C=k=1`. Let its entries be a_s,b_s,c_s and put

    xi_s=s^(-1/2)(-b_s/a_s,1).

Then

    Theta_s xi_s=(0,s^(-1/2)[c_s-b_s^2/a_s]),
    c_s-b_s^2/a_s=s/3+O(s^2),
    xi_s^T Theta_s xi_s=1/3+O(s).                    (BCA17)

Take a two-dimensional latent Gaussian g_I and replace the
oscillation in BCA12 by `cos(xi_s.z)`. Observe with g_(Theta_s),
holding this chosen latent frequency FIXED during a covariance
derivative. The exact general Gaussian formula has observed
frequency `(I+Theta_s)^(-1)xi_s` and damping

    exp[-xi_s^T Theta_s(I+Theta_s)^(-1)xi_s].

The damping tends to `e^(-1/3)`, while the vertical component of
the observed frequency is `s^(-1/2)+O(s^(1/2))`. Repeating the
same Gaussian averaging yields

    J_phys/E
      =-(1/2)p(1-p)a epsilon e^(-2/3)s^(-1)
          +O(epsilon^2/s)+O(s^(-1/2))+O(1),

    T_3/E+partial_(Theta_vv)E/E
                              <=C[1+epsilon^2/s].   (BCA18)

Thus the pointwise compression difficulty is compatible with
approaching a paid pure-velocity covariance through the natural
kinetic region. BCA18 does NOT prove that its negative term
persists over a whole physical-time interval, that the actual
characteristic has an unbounded Jacobian loss, or that the data
carry a vanishing native information budget. Those would be
different claims requiring additional arguments.

## 5. Exact remaining action

The backward characteristic proposed after CDF is valid and has
the quantitative covariance bounds BCA4. A closure must now pay
the compression in BCA8 using more than the pointwise positivity
of the SLP third form, or must formulate a different material
measure whose native trace already contains the appropriate
Jacobian. Signed physical-time cancellation, an actual native
trace inequality, and a controlled tube construction remain
possible. Neither CDF nor this note rules them out.

Exact sources independently read:

- CDF, `covariance_domain_oblique_boundary_flux.md`,
  `b7ad92029c8732bb23db81b093ee22a2f68f6b43`; our matching audit
  `receiving_trace_audit_covariance_domain_flux.md`,
  `96ae57f0da32bf2d5faab464d8305c5ba5b6fb82`.
- CTJ, `covariance_transport_and_linear_label_jensen_gap.md`,
  `fc1c2b70cc772bb32d4d8de868738af9bc837bd2`.
- SLP original source, `sublinear_overlap_linear_tensor_potential.md`,
  `7879700e381e7b3ac2a2572ad3c697e79888163c`; the scalar algebra
  and covariance conventions used here are unchanged by its
  later source-preserving update.

The complete target remains unresolved.
