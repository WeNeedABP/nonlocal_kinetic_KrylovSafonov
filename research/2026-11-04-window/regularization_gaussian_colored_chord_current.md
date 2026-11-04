# Gaussian velocity observations: a paid colored chord current

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: GCC. Status: complete auxiliary estimate; independent audit
requested. This extends the coefficient-current payment to Gaussian
velocity observations. It does not pay their mixed horizontal Fisher term.

Frozen inputs read: VOF, `regularization_velocity_observation_horizontal_flux.md`,
`1604c8c4a3612bb53d0aa69b42ff5ad29a15a338`; and VCC,
`core_velocity_observation_colored_current.md`,
`73692896ea51051c34296cea82fb197c2dc4f5b7`.
The Gaussian comparison below is proved directly. It does not substitute
a uniform Gaussian shift ratio into the heavy-tail proof.

## GCC1. Observation experiment and conditional Gaussian moments

Use VOF's actual bounded-jump law on a time interval contained in [0,1]:
the jump cutoff is epsilon, and

    lambda_0 I <= (1/2)int ww^T n_t(dw) <= Lambda_0 I.

Retain the initial bit I. Choose delta>=epsilon. Let the velocity
observation be V_t+delta H, where H is an independent standard Gaussian
in R^d. Any common independent spatial observation X_t+eta H_x may be
retained, with a positive smooth kernel having bounded logarithmic
derivatives. It can be chosen after the common decoder as in VOF4.

Let rho_i be the tagged observed subdensities, rho=rho_0+rho_1,
pi=rho_1/rho. Conditional expectations below are for the actual
observation O=(t,x,v); write E_O for a regular conditional expectation.
The latent standard Gaussian is H=(v-V_t)/delta in this experiment.

Fix a common measurable decoder b(t,x) in [0,1], independent of v. Put

    Ebit=I-b(t,x),
    r(O)=E_O |Ebit|,             D=int rho r dt dx dv,
    P_j(O)=E_O(1+|H|)^j,
    W_j(O)=E_O exp(j|H|).                                  (GCC1)

Thus 0<=r<=1. All finite moments of P_j and W_j are bounded under
rho dt dx dv by constants depending only on d,j and the moment power.
For example conditional Jensen gives

    int rho W_j^p <= E exp(jp|H|),
    int rho P_j^p <= E(1+|H|)^(jp),                         (GCC2)

with a factor at most one from the time interval. These bounds are
independent of the prior, its predictable row, eta, epsilon and delta.

## GCC2. Derivatives of the posterior have a paid Gaussian bound

Write q=rho_1 and e=pi-b. Differentiating the Gaussian density gives

    D_v rho/rho =-delta^(-1) E_O H,
    D_v^2 rho/rho =delta^(-2)E_O[H tensor H-I_d].

The corresponding formulas for q-b rho have an additional factor
Ebit inside the conditional expectation. Conditional Cauchy--Schwarz
and |Ebit|<=1 imply

    E_O[|Ebit|(1+|H|)^j] <=sqrt(r P_(2j)).                 (GCC3)

The quotient rule consequently yields

    |grad_v pi|<=C delta^(-1)sqrt(r P_2),
    |D_v^2 pi|<=C delta^(-2)sqrt(r P_4).                   (GCC4)

For the second line, the terms are D_v^2(q-b rho)/rho,
e D_v^2 rho/rho, and two products of grad_v pi with grad_v rho/rho.
Use |e|<=r, P_1<=sqrt(P_2), and P_2<=sqrt(P_4) to obtain exactly
the displayed bound. No pointwise bound independent of H is claimed.

For every fixed theta in (0,1), Holder's inequality and GCC2 give

    int rho |grad_v pi|^2 <=C_theta delta^(-2)D^theta,
    int rho |D_v^2 pi|^2 <=C_theta delta^(-4)D^theta.        (GCC5)

Indeed r^p<=r for p>=1, while the remaining conditional Gaussian
moment factors have all finite moments. Taking theta=1/2 suffices
for the application below.

## GCC3. The exact chord matrices have all conditional moment bounds

Let G_i be VOF2's exact positive Taylor-segment matrix, now with the
Gaussian velocity kernel. At a latent source and a receiving segment,
write a=w/delta, so |a|<=1. The exact density ratio is

    p_delta(v-V-theta w)/p_delta(v-V)
                  =exp(theta a.H-theta^2 |a|^2/2).          (GCC6)

It is bounded above by exp(|H|) and below by exp(-|H|-1/2).
These are random conditional moment bounds, not uniform pointwise
ratios in the observation coordinate.

Write G=G_0+G_1, A=G/rho. The original covariance bounds, applied inside
the latent expectation before averaging, give matrix inequalities

    lambda_0 e^(-1/2) E_O[e^(-|H|)] I <= A
                                      <= Lambda_0 W_1 I.  (GCC7)

In particular A is positive definite. Since
1/E_O[e^(-|H|)]<=E_O[e^(|H|)], one also has

    ||A||+||A^(-1)||<=C_(lambda_0,Lambda_0) W_1.            (GCC8)

Thus every finite moment of A and A^(-1) under the observed occupation
is bounded uniformly. This is weaker than pointwise uniform ellipticity;
it does not itself put the observed equation within the local Krylov
theorem's hypotheses.

Define the colored covariance matrix

    R=G_1-pi G,
    Hcol=G_1-bG.

The same segment formula, with Ebit retained at the SAME observed x,
and GCC6 imply

    |Hcol|/rho<=C Lambda_0 E_O[|Ebit|e^(|H|)]
                          <=C Lambda_0 sqrt(r W_2).

Since R=Hcol-eG, |e|<=r and W_1<=sqrt(W_2),

    |R|/rho<=C Lambda_0 sqrt(r W_2).                     (GCC9)

Consequently, for every fixed theta in (0,1),

    int |R|^2/rho<=C_theta Lambda_0^2 D^theta.             (GCC10)

## GCC4. The rough information current is paid without spatial derivatives

Combining GCC4 and GCC9 pointwise gives

    |R:D_v^2 pi|
          <=C Lambda_0 delta^(-2)rho r sqrt(W_2 P_4).

The multiplier sqrt(W_2 P_4) has every finite moment under rho by GCC2
and another application of Holder. Therefore

    int |R:D_v^2 pi|
                    <=C_theta Lambda_0 delta^(-2)D^theta,  (GCC11)

for every fixed theta in (0,1). Similarly, GCC4 and A<=Lambda_0 W_1 give

    int G:(grad_v pi tensor grad_v pi)
                    <=C_theta Lambda_0 delta^(-2)D^theta.  (GCC12)

These are absolute estimates integrated over the same actual time
interval. There is no dependence on eta or on a spatial modulus of b.
They apply although the global Gaussian likelihood ratios are unbounded.
For theta=1/2, each bound is C delta^(-2)sqrt(D).

The fixed x-only decoder from VOF has the same integrated error D for
every independent velocity observation: integrating in v removes that
kernel altogether. Hence no new decoder transfer is required in
switching VCC's heavy-tail observation to the present Gaussian one.

For the paid deletion family, delta=epsilon=N^(-1/2),
N=c log(1/alpha), and D decays like a positive power of alpha up to
logarithms. Thus delta^(-2)D^theta=N D^theta tends to zero for every
fixed theta>0. In particular the Gaussian rough coefficient information
current is now paid in that application.

## GCC5. Exact Gaussian horizontal term remains

For this kernel the horizontal current has the exact Stein form

    B_i=-delta^2 grad_v rho_i,
    C=B_1-pi B=-delta^2 rho grad_v pi.                     (GCC13)

Let E(t)=int rho pi(1-pi) dx dv. Its exact quadratic information balance
is therefore

    E(b)-E(a)
       =2 int_a^b int G:(grad_v pi tensor grad_v pi)
        -2 int_a^b int R:D_v^2 pi
        -2 delta^2 int_a^b int rho grad_v pi.grad_x pi.     (GCC14)

For fixed eta,delta>0 all terms are legitimate. Gaussian derivative
moments give the velocity integrations above. The spatial kernel's
bounded logarithmic derivatives bound |grad_x pi| by C/eta, and
GCC5 then makes the mixed integral finite. The L1 time chain rule for
q^2/rho and cutoff argument are the same as in VCC4: its first
derivatives are bounded on 0<=q<=rho, and the convolved forward currents
have finite L1 derivatives for each fixed positive observation width.

The first two terms in GCC14 are o(1) for the deletion family. The
mixed Fisher term is retained exactly. A bound on grad_v pi cannot
control it in the presence of arbitrarily fine spatial oscillations.
HQC's counterexample to action-only horizontal rigidity remains
relevant to any proposed simplification.

The new result is the Gaussian coefficient-current payment and the
conditional moment ellipticity of its exact chord matrix. No unblurred
density, overlap, or complete Holder conclusion is asserted.

