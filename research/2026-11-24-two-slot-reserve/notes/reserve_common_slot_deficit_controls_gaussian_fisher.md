# A common native slot has small Gaussian Fisher at the natural scale

Date: 24 November 2026 UTC. Author: /root/two_slot_reserve.
Identifier: **CDF38**.
Status: proved continuous-prior scalar-envelope estimate; independent
audit requested. The conditional Gaussian entropy construction in Section 3
was proposed by /root and checked and completed here. The exact source
deficit contraction in Section 2 and the final constants were derived here.
This is not a complete current theorem or a target regularity claim.

## 1. Statement with the actual scalar Moreau optimizer

Let mu be ANY finite positive Borel measure on R^n of mass M>0;
no atomicity, density, or second-moment assumption is imposed. Let
Gamma be positive definite, K=K_Gamma the normalized centered Gaussian,
and P=K*mu. Let 0<=v<=1 be the actual scalar native feature. Fix
0<p<1, m=2/p, k>0, c=(k+1)/k, and use the scalar QSE objective

    Q_k(v)=c inf_(s>=0){N_p(s)+k int(v-s)^2dmu},
    N_p(s)=int P^(1-p)[K*(s^m mu)]^p.                (F1)

Use its ACTUAL source minimizer s and standard Euler equation

    B_o s^(m-1)=k(v-s),
    R_o=[K*(s^m mu)]/P, B_o=K*(R_o^(p-1)).          (F2)

These are the fixed-stage source identities of QSE37, blob
`ffc8eb9089f566b50757e9585d72eb0c371b3139`, and QSL37, blob
`6a6785bc7c7751d3f270abc2f932e53d56fc5a68`. The result below applies
whenever this actual optimizer is defined, including their continuous
priors. Products at s=0 are interpreted by their nonnegative kernel
integrals; a completely zero slot has zero Fisher and is trivial.

For a physical matrix L define the literal optimized Gaussian Fisher

    V_Q=c p(1-p) int P R_o^p |L^T grad log R_o|^2dy,
    kappa^2=||Gamma^(-1/2)L||_op^2,
    D_v=int(1-v)dmu.                                (F3)

The convention is that d/dh Q(Gamma+2h LL^T)|_(h=0)=V_Q.
The claim is the explicit bound

    V_Q <= kappa^2[16 D_v+5 n p M].                (F4)

Consequently, if the ACTUAL covariance is Gamma=p Sigma, then

    p V_Q <= ||Sigma^(-1/2)L||_op^2
                                    [16 D_v+5 n p M]. (F5)

Since 1-v<=1-v^2, the right side can use the actual native quadratic
deficit instead. Thus D_v=O(w), w=1/k, implies p V_Q=O(w+p) on
a band where Sigma and L have the stated uniform bounds. No finite
mixture approximation or inference from a small value to a small
derivative is used.

## 2. The source optimum contracts its deficit from the pure common slot

Put t_0=k/(k+1)=1/c. First,

    0<=s<=v,  ess sup s<=t_0.                       (F6)

The first assertion is F2. For the second let a=ess sup s>0.
Then R_o<=a^m, so B_o>=a^(2-m). At sources with s tending to a,
F2 and v<=1 give k(1-a)>=a. This proves a<=t_0 without assuming
that the supremum is attained. The case a=0 is trivial.

The integrated Euler equation is sharper than its crude bound M/k.
With rho_y(dz)=K(y-z)mu(dz)/P(y), conditional Holder gives

    E_(rho_y)s^(m-1) <= R_o(y)^((m-1)/m).

Fubini and F2 therefore give

    k int(v-s)dmu
      =int P R_o^(p-1) E_(rho_y)s^(m-1)dy
      <=int P R_o^(p/2)dy <=t_0 M.                 (F7)

In particular all these nonnegative integrals are finite. Subtracting
the pure-slot shrinkage M/(k+1)=t_0 M/k gives the exact useful
one-sided contraction

    int(t_0-s)dmu
       =D_v+int(v-s)dmu-M/(k+1) <= D_v.             (F8)

Normalize the actual feature and output by

    t=s/t_0 in[0,1], A=t^m,
    R=[K*(A mu)]/P in(0,1], g=R^p,
    I=int P g, D_g=M-I.                             (F9)

Conditional Jensen gives g=(E_rho t^m)^p>=E_rho t^2. Hence

    D_g<=int(1-t^2)dmu
        <=(2/t_0)int(t_0-s)dmu <=(2/t_0)D_v.       (F10)

This bound is about the exact source optimizer. It has no additional
1/k error. The normalization by t_0 is essential: the pure common
slot has s=t_0, not s=1.

## 3. A general conditional Gaussian entropy estimate

The rest of the argument first applies to ANY measurable A in[0,1]
with positive A mu mass, with R,g,I,D_g as in F9. Set

    B(z)=int K(y-z) R(y)^(p-1)dy >=1,
    dnu(z,y)=dmu(z) K(y-z) A(z) R(y)^(p-1)dy,
    dpi(z,y)=dmu(z) A(z) B(z) K(y-z)dy.             (F11)

Both measures have the SAME total mass I. The output marginal of
nu is P g dy; its source marginal is A B mu. Pi retains that source
marginal and assigns it the original Gaussian noise. These are
analytic comparison measures, not new physical populations or rows.

B is finite at A mu-almost every source because int A B dmu=I<=M.
Its value at an A=0 source does not affect either measure. The
conditional likelihood ratio is R(y)^(p-1)/B(z). Its equal-mass
relative entropy is exactly

    D(nu||pi)
      =[(1-p)/p] int P g(-log g)dy
                                     -int A B log B dmu
      <=[(1-p)/p] D_g.                              (F12)

Here B>=1 and -g log g<=1-g. There is no subtraction of two
uncontrolled infinities. At each source, convexity of x log x for
x=R^(p-1)>=1 gives

    B log B <= int K R^(p-1) log[R^(p-1)].

After multiplication by A mu and Fubini, the right side is the
first, finite term in F12. It bounds the nonnegative second term.
The conditional entropy is nonnegative, so its integral is a genuine
finite relative entropy with the asserted formula.

Let xi=Gamma^(-1/2)(y-z). Under pi, conditional on z, xi is a
standard n-dimensional Gaussian. Its exact exponential moment is

    I^(-1) int exp(|xi|^2/4)dpi=2^(n/2).

The entropy variational inequality, first with bounded truncations
of |xi|^2 and then by monotone convergence, therefore proves

    int |xi|^2 dnu
       <=4 D(nu||pi)+2 n I log 2.                  (F13)

This step needs no moment assumption on the physical source z.
Only the Gaussian NOISE, whose reference law is explicit, is used.

## 4. Tilted and ordinary posterior score means

Let rho_y be the ordinary posterior in Section 2. The conditional
source law of nu at y is the tilted posterior

    rho_y^A(dz)=A(z)rho_y(dz)/R(y).

Write b(y)=E_(rho_y)xi and a(y)=E_(rho_y^A)xi. Differentiating the
two Gaussian convolutions gives the exact score identity

    Gamma^(1/2) grad log R=b-a.                    (F14)

Conditional Jensen and F13 give

    int P g |a|^2dy <=int |xi|^2dnu
                       <=4D(nu||pi)+2nI log2.

For the ordinary mean, g<=1 and the original joint Gaussian noise
give

    int P g |b|^2dy <=int P|b|^2dy<=n M.           (F15)

Combining the squared triangle inequality, F12 and I<=M yields

    int P g |Gamma^(1/2)grad log R|^2dy
       <=8[(1-p)/p]D_g+n(4 log2+2)M.               (F16)

This is the requested derivative control. Its proof uses the exact
conditional entropy and Gaussian moment, not the false assertion
that a small gap has a small derivative at every covariance.

## 5. Return to the actual scalar Moreau Fisher

The normalized and original outputs satisfy

    R_o=t_0^m R, R_o^p=t_0^2 g,
    grad log R_o=grad log R, c t_0^2=t_0.

Thus F3, F16, and 4 log2+2<5 give

    V_Q <= t_0 kappa^2
                        [8(1-p)^2D_g+5 n p(1-p)M]
         <=t_0 kappa^2[8D_g+5npM].                 (F17)

Inserting F10 proves F4, including its constants. F5 follows from
p kappa^2=||Sigma^(-1/2)L||_op^2. This calculation retains the
actual QSE normalization c; no factor p or k has been absorbed
into an unspecified covariance convention.

For example, if the same observer has Gamma'(t)=-2a(t)p LL^T,
then its literal common-slot copy is -a(t)p V_Q. On a band with
a(t), Sigma^(-1), and L bounded, F5 bounds the magnitude of that
copy by C[D_v(t)+pM]. If its actual history gives D_v(t)<=Cw,
the whole band contributes O(w+p). No selector independence from
the observer parameter is required: the estimate holds separately
for EVERY finite prior and its own actual source optimizer.

## 6. Scope for continuous-history screens

This estimate supplies the common scalar-slot copy bound when the
native common feature is close to one on the ACTUAL full prior.
It is uniform over continuous or singular priors and over their
source locations. It therefore avoids the unresolved step of
approximating a continuous kinetic history by a fixed atomic
calibration with uniform derivative control.

It does not control the remaining rare slot, its full physical
current, or a rough-row covariance. It also does not erase a
far spectator's deficit: if a nominal common feature vanishes on
an O(1) spectator mass, then D_v is O(1), and F4 says exactly that.
A localized-block or separated-source argument would have to be
proved before applying an O(w) conclusion in that situation.

This is the ORIGINAL single-slot QSE feature v on the full prior mu.
It must not be confused with a WCM one-hot slot on a different
tagged carrier. The entropy lemma F11--16 is general, but the
source-deficit contraction F8 uses the native v and scalar source
equation of the specific functional F1.
