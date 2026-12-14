# Exact power and penalty derivatives of the one-hot Moreau gap

Date: 24 November 2026 UTC. Author: /root/two_slot_reserve.
Identifier: **PKD38**.
Status: exact entropy identities and parameter derivatives in the stated
positive-band scope. The root proposed the key source-tilt identity and
power derivative; this note independently derives them and records all
covariance and native-current qualifications. No annealing closure is
claimed.

## 1. Same functional, actual decisions, fixed parameter convention

Use GEM38,
`reserve_one_hot_gap_entropy_and_influence_moments.md`,
blob `89dda5e0947580561628fca950defa862ca0d020`, and WCM38,
blob `907571e07a7901c9c772233e6f7481659d82c686`.
Let nu_0,nu_1 be finite tagged measures of total mass M, with one-hot
targets, P=K_Gamma*(nu_0+nu_1), 0<p<=1/4, m=2/p,
k>=1, t_0=k/(k+1), and c=1/t_0.

The active source optimum is s_i=t_0 b_i, 0<b_i<=1. Define

    R_i=K*(b_i^m nu_i)/P, g_i=R_i^p,
    B_i=K*(R_i^(p-1)), a_i=b_i^m B_i,
    Z=Q_car-M, T_2=sum_i int(1-b_i)^2dnu_i,
    E=sum_i int P g_i(-log g_i).

The original output is R_(o,i)=t_0^m R_i. All measures below are
analytic source/output measures for this same optimum; they are not
new physical laws. Empty tags may be omitted.

## 2. The source tilt is close to the original tagged prior

The canonical source equation gives EXACTLY

    a_i=b_i+k b_i(1-b_i),
    a_i-1=(1-b_i)(k b_i-1).                         (P1)

Indeed B_(o,i)=t_0^(2-m) B_i and
B_(o,i)s_i^(m-1)=k(1-s_i). Multiplication by b_i and division
by t_0 gives P1. GEM's identity int(1-b)dnu=Z/k then implies

    int(1-a)_+dnu<=Z/k.                            (P2)

The total tilted mass is I=sum_i int P g_i=int a dnu, with

    I-M=(1-1/k)Z-kT_2.

Therefore

    int(a-1)_+dnu<=Z,
    int|a-1|dnu<=(1+1/k)Z.                         (P3)

This is a statement about the actual source marginal of the tilted
joint measure, not about pointwise smallness of its density.

Since -x log x<=1-x for 0<x<=1,

    int(-a log a)_+dnu<=Z/k.                       (P4)

Also a<=1+k, so x log x<=[1+log(1+k)](x-1) for
1<=x<=1+k gives

    int(a log a)_+dnu<=[1+log(1+k)]Z.               (P5)

In particular the complete signed source entropy is finite and
has the retained bounds -Z/k<=int a log a<=C Z log(e k).
The generalized relative entropy int[a log a-a+1]dnu is bounded
by C Z log(e k) as well, using P3. The source tilt thus has a
quantitative marginal cost when the gap is small.

## 3. Two different conditional entropies and their exact relation

For each slot use the tilted joint measure

    dN_i(z,y)=nu_i(dz)K(y-z)b_i(z)^m R_i(y)^(p-1)dy.

Its source marginal is a_i nu_i, and its output marginal is
P g_i dy. Let T_source be its entropy relative to the ORIGINAL
base posterior at each output:

    T_source=sum_i int dN_i log[b_i(z)^m/R_i(y)]>=0. (P6)

The base posterior is on the full tagged prior. The logarithm in
P6 includes its tag probability; it is not a comparison only
within the old matching tag. The equal-mass reference measure
in slot i is g_i(y)K(y-z)nu(dz)dy.

Let D_noise instead be its conditional NOISE entropy, retaining
its actual source marginal and comparing the conditional output
to the original Gaussian. GEM8 states

    D_noise=[(1-p)/p]E
                        -sum_i int a_i log B_i dnu_i>=0.       (P7)

Both entropies are finite. In fact integration in P6 gives

    T_source=E/p+(2/p)int a log b dnu.              (P8)

The second term is nonpositive. Conditional relative entropy
and E<infinity ensure that it cannot be minus infinity; this can
also be justified by truncating the logarithms in the sourcewise
conditional Jensen formula. Thus 0<=T_source<=E/p.

Using log B_i=log a_i-m log b_i in P7 gives the exact identity

    D_noise=T_source-E-int a log a dnu.             (P9)

Combining P4 with P9 proves the particularly useful bound

    D_noise<=T_source+Z/k.                          (P10)

The nonpositive output term -E has not been replaced by a
positive clock. P9 is the primary identity; P10 is only its
declared one-sided consequence. Neither entropy is the relative
entropy of a newly evolved source population.

## 4. The fixed-covariance power derivative pays T_source exactly

For the derivative statement assume compact tagged source supports,
positive color masses, and a fixed positive covariance band. Work
locally with p bounded away from zero and k bounded away from zero.
Then the unique source minimizer and canonical backprojections have
the usual positive-band continuity; on source compacts the active
s_i are bounded away from zero. Gaussian domination justifies the
following derivative and the envelope argument. The algebraic
identities above require only their finite integrals, but an
unqualified singular-p differentiation is not asserted.

Freeze the source s while differentiating p. The exponent m=2/p
MUST be differentiated as well. With

    A_(o,i)=K*(s_i^m nu_i), R_(o,i)=A_(o,i)/P,

one has

    partial_p A_(o,i)=-(2/p^2)K*(s_i^m log s_i nu_i),

and hence

    partial_p N_total
      =sum_i int P R_(o,i)^p[
             log R_(o,i)-m E_(tilted posterior)log s_i]
      =-t_0^2 T_source.                            (P11)

The factors t_0^m cancel INSIDE the logarithm because
s_i^m/R_(o,i)=b_i^m/R_i. The output mass factor is t_0^2.
At fixed k the fidelity term has no explicit p derivative, and
source-minimizer derivatives cancel by the envelope equation.
Multiplying by c=1/t_0 therefore proves

    -partial_p Q_car |_(Gamma,k,nu fixed)
       =-partial_p Z |_(Gamma,k,nu fixed)
       =t_0 T_source.                              (P12)

In particular decreasing p at fixed Gamma creates the favorable
term (-p')t_0 T_source. This is an exact fixed-covariance statement,
not a statement about the total derivative along Gamma=p Sigma.

## 5. The fixed-power penalty derivative and its exact bounds

Now freeze p,Gamma,nu and differentiate k, retaining c=1+1/k.
The envelope formula gives

    partial_k Q_car
       =int(1-s)^2dnu-N_total/k^2.

Since N_total=k int s(1-s)dnu, this is

    partial_k Z
       =int(1-s)(1-b)dnu
       =Z/[k(k+1)]+t_0 T_2.                       (P13)

Consequently

    Z/[k(k+1)]<=partial_k Z<=Z/k.                  (P14)

The upper bound uses T_2<=int(1-b)dnu=Z/k.
The derivative of the normalization c is essential for P13.
Changing the penalty is not a free gain independent of the gap.

## 6. What a varying-parameter actual law would have to retain

For a true stopped one-hot carrier, if all positive-band
differentiations and the actual-law passage are justified, the
parameter contribution to the complete gap derivative is

    -t_0 p'(t) T_source
       +k'(t){Z/[k(k+1)]+t_0 T_2}.                (P15)

It must be added to the LITERAL physical insertion current, the
literal covariance derivative, and the receiver-located death
measure of SKM38. There is no native-amplitude material term for
a constant one-hot stopped target. For the algebraic WCM carrier
v_i^2 mu, its own complete native material and carrier terms remain
present; P15 changes none of them.

In particular a choice Gamma(t)=p(t)Sigma(t) has the additional
covariance variation p'(t)Sigma(t), besides p(t)Sigma'(t). If
p'<0, that new Gaussian copy has the unfavorable sign. It cannot
be dropped while retaining the favorable power term P12. Likewise
the native fine scale retains its p factor and the declared
observer amplitude. A limit p->0 requires the corresponding
positive-band approximation and parameter order.

P10 suggests a possible way to pay a proven conditional-noise
entropy cost by the explicit power derivative. It does not prove
that the full physical rough-row current has that cost, that the
extra covariance derivative is paid, or that the fine endpoint
and genuine killing terms close. Those remain distinct mathematical
obligations.
