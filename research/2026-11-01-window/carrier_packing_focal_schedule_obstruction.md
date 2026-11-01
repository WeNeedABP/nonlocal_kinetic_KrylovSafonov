# A limited time-cover obstruction for repeated focal writing

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: proved diagnostic for the literal near-focus JFG ramp mechanism.
This is not an obstruction to general common-field occupation graphs.

## FSO1. A necessary writing cost in the JFG ramp

Consider a ramp writing epsilon f cos(k y-v), with 0<epsilon<=1/8,
inside a time interval of length at most h and at distance at most h
from its focus T. Assume the actual positive formula is

    rho=p+epsilon H f cos(k y-v),
    q=p-epsilon H' L_g^(-1)(f cos(k y-v)),
    g=T-t,  H'>=0,  integral H'=1,

where p<=C f, q>=0, and the shifted-frequency approximation has been
chosen sufficiently accurate that

    |L_g^(-1)(f cos(k y-v))
             -(gk)^(-sigma)f cos(k y-v)|
                 <=(1/4)(gk)^(-sigma) f

on the support of H'. These are the conditions used in JFG, with an
arbitrarily stronger inverse approximation available by increasing k.
At a point where cos(k y-v)=1, positivity of q implies

    (3/4) epsilon H' (gk)^(-sigma) f <= C f.

Hence H'<=C epsilon^(-1)(hk)^sigma. Integrating over its support gives

    epsilon <= C k^sigma h^(sigma+1),
    1/k <= C epsilon^(-1/sigma) h^(1+1/sigma).       (FSO1)

Thus the same scaling used to guarantee positivity also gives a
necessary cost for this particular monotone writing formula.

## FSO2. Literal replication does not supply positive-time decoding

For a digit focused at T_n, the physical phase is

    k_n x + [k_n(T_n-t)-1]v.

To retain its common velocity phase -v to a fixed bounded error, t
must lie in a window W_n of length O(1/k_n) around T_n. Suppose a
countable family of such near-focus ramps has horizons h_n with
sum h_n<infinity, and all digit amplitudes are the same positive
epsilon. FSO1 implies

    sum |W_n| < infinity.

Consequently almost every t belongs to only finitely many W_n. The
limsup of these windows cannot provide the infinitely many coherent
constant-amplitude digits used by the JFG decoder. More precisely,
for p=sigma/(sigma+1),

    sum |W_n|^p <= C sum h_n < infinity,

so the Hausdorff p-measure of that limsup is zero. This conclusion
applies, for example, when the writing intervals are disjoint and
their lengths are bounded below by a fixed multiple of h_n, as in
the JFG schedule h_(n+1)<h_n/2.

One can also allow varying amplitudes epsilon_n. On a bounded time
window, put ell_n=min(1,C/k_n). FSO1 implies

    h_n >= c epsilon_n^(1/(sigma+1))
                    ell_n^(sigma/(sigma+1)).

Since epsilon_n<=1 and ell_n<=1,

    epsilon_n^2 ell_n <= C h_n.

Fubini therefore gives

    sum_n epsilon_n^2 1_(W_n)(t)<infinity
                                   for Lebesgue-a.e. t.       (FSO2)

The squared-amplitude divergence needed by the usual independent
Riesz digit separation cannot be obtained at almost every time from
these coherent windows alone.

## FSO3. Exact limitations

The horizon summability and near-focus assumptions are essential to
this calculation. Disjoint short ramps located far before their foci
need not have summable focus distances; FSO1 does not apply to them
with their ramp lengths in place of h. Retaining all old modes through
such long later evolution would require a new positive-row argument.

Moreover, a common velocity phase is only sufficient for decoding.
Digits with substantially different velocity phases can still contain
information about velocity. No claim is made that their information
vanishes, or that all possible common-field constructions reduce to
this decoder. FSO2 is a restriction on literal focal replication, not
a proof of the positive-time carrier gate or the Holder target.

