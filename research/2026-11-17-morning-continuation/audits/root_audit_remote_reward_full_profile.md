# Independent audit of the full-profile ordinary joint-current estimate

Date: 2026-11-17 UTC. Auditor: /root.
Object: RJF27 v1, notes/audit_pressure_remote_reward_joint_current_full_profile.md.
Frozen blob: 08321ddf2a40eb0f802005aee32dc654e9a107e6.
Verdict: **NO_GAP_FOUND within the stated fixed-width, q=1, one-color scope.**

## Assertions actually checked

RJF extends the independently checked RJC joint-current decay from the
narrow profile range beta<P-3 to every 1<beta<P-2 in ORD26, where
P=1+2sigma and 3/2<sigma<2. It bounds the absolute current, not merely
a signed cancellation. Its conclusion is auxiliary: it gives neither
a target estimate nor a uniform statement as observation noise vanishes.

I read the complete proposed proof, and checked its new density argument
against the original-product ground likelihood and the existing RJC/OAF
definitions. The following details are essential.

1. With m_g=1+sigma and a=p-m_g, multiplication by the terminal ground
factor changes the velocity weight p to a exactly. The bounded potential
then gives the original-law upper bound. Its allowed range m_g<p<P is
equivalent to 0<a<sigma, and the spatial tail gamma=m_g-a=P+1-p is
strictly greater than one. The initial velocity density is g/int g,
not eta; eta is recovered by the full likelihood.

2. Integrating one large original mark over its age gives
J_a(x)=max(1,|x|)^(-(m_g-a))/(m_g-a). The Jacobian is 1/r and the age
range is 0<r<min(1,|x|). This is an integrable density at the exact
exponent needed. The mark is not held a fixed positive time away from
the endpoint.

3. The bounded-jump original process has exponential maximal moments
on the finite interval, so both its terminal displacement and integrated
position displacement can be included. For every finite large-mark
count, the weighted convolution has at most one weighted factor.
The polynomial count factor and the exponential convolution constant
are summable against 1/n!. Every number of marks is included. Compact
X_0 may be singular: the independent initial velocity already provides
the first spatial density factor.

4. The choice p=P+1-beta lies strictly in (3,P), hence above m_g.
The weighted spatial tail equals beta. Convolution of two integrable
polynomial tails of that same exponent is bounded by a constant times
the same tail; no critical logarithmic loss occurs because beta>1.
At fixed positive epsilon_0 the Student kernel is comparable to that
tail. A compact-mass denominator therefore yields a uniform conditional
p moment at every output.

5. With the same nonnegative harmonic reward U_D, both factors retain
reward dependence:
|b_D'|<=C E_y[U_D<V>], and
|E_y[e_D A^2]|<=C E_y[U_D<V>^2].
These follow by expanding the exact residual-score derivative and the
centered pressure, using the fixed covariance floor and the just-proved
conditional third moment. In particular the expansion does not replace
U_D by a generic bounded field before estimating the derivative.

6. Conditional Holder bounds their product by C u_D^(2-3/p).
The actual full-path tail supplies E U_D<=C D^-P and the Student
comparison supplies sup_y u_D<=C D^(beta-P). Hence the absolute current
is at most C D^[-P-(P-beta)(1-3/p)]. Since
p=P-beta+1, the extra exponent is
delta=(P-beta)(P-beta-2)/(P-beta+1)>0, precisely RJF2.

The inherited OAF finite-D risk lower bound R_D>=cD^-P then gives
|T_D|/R_D<=C D^-delta. The ORD weighted-error/damping separation is
consistent with this: that larger unsigned error is not the current.

## Limitations retained

The conditional density proof uses the explicitly additive original
q=1 law and its exact ground likelihood. It is not asserted for arbitrary
adaptive measurable rows. Constants depend on the fixed Student profile
and width. The immutable label in this calibration is I=0; the tested
field is the live remote reward U_D. No nondegenerate original-color
coarse face follows. The full target remains unresolved.
