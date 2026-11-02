# Centered velocity smoothing legalizes the angular barrier at every order

Date: 2026-11-02. Author: `/root/lower_activity`, independently
reconstructing the regularization proposed by `/root`.
Status: proved actual-row passage. It removes a C2-limit restriction
in ACB/AAP; it does not enlarge their ellipticity class by itself.

## CBR1. Exact hypotheses

Let D'=Y and let the actual predictable even Y jump row belong to
a fixed stable-bounded class of order sigma. Suppose a deterministic
potential U(D,Y), with 0<q<min(1,sigma), has:

1. Uniform q-Holder continuity in Y, with constant C_q independent
   of D, and growth at most C_q(|Y|^q+|D|^(q/(1+sigma))).
2. For EVERY fixed row K in that class, the distributional inequality

       Y partial_D U+L_K U>=2delta_0(D)|Y|^(q+1)-C_*. (CBR1)

3. An absolutely integrable D majorant for its symmetric jump
   increments on compact D intervals, locally uniformly in Y.

For the angular lift of ACB/AAP, condition3 follows from

    integral |delta_w^2 U(D,Y)| |w|^(-1-sigma)dw
       <=C_q r^(q-sigma),
    r=(b|D|)^(1/(1+sigma)).

This follows directly from the bounded absolute curvature of the
Gaussian angular profiles; no decay in the angular variable is needed.
Its D exponent is (q-sigma)/(1+sigma)>-1 at EVERY stable order.
The transport/interface distribution is likewise locally integrable
apart from its explicitly retained positive delta measure.

## CBR2. Two regularizations and the only commutator

First convolve the WHOLE potential in D by a smooth nonnegative
probability eta_delta supported in (0,delta), writing U_delta.
Hold K fixed inside this test convolution. By CBR1 and absolute
Fubini,

    Y partial_D U_delta+L_K U_delta
                 >=2eta_delta(D)|Y|^(q+1)-C_* .       (CBR2)

Moreover its D derivative has the uniform Y Holder estimate

    |partial_D U_delta(D,Y-z)-partial_D U_delta(D,Y)|
          <=C_q ||eta'_delta||_1 |z|^q
          <=C'_q delta^(-1)|z|^q.                   (CBR3)

Now convolve in Y by a smooth compactly supported centered probability
rho_epsilon, of width epsilon, and call the test U_(delta,epsilon).
The jump operator commutes with this SECOND test convolution while
the same K(w) is held fixed. The transport coefficient does not
commute, and its exact extra term is

    C_(delta,epsilon)(D,Y)
      =integral z rho_epsilon(z)
                         partial_D U_delta(D,Y-z)dz
      =integral z rho_epsilon(z)
          [partial_D U_delta(D,Y-z)-partial_D U_delta(D,Y)]dz.

The second equality uses the zero first moment of rho_epsilon. Hence

    |C_(delta,epsilon)|<=C_q epsilon^(1+q)/delta.    (CBR4)

It follows that the smooth test obeys, for every admissible row,

    (Y partial_D+L_K)U_(delta,epsilon)
      >=2eta_delta(D) integral rho_epsilon(z)|Y-z|^(q+1)dz
         -C_*-C_q epsilon^(1+q)/delta.              (CBR5)

At an actual current state one now inserts its actual predictable K.
No coefficient has been convolved or evaluated at a translated state;
the deterministic inequality held for every K before either average.
This is why arbitrary state/history dependence is preserved.

## CBR3. Ito and the ordered removal

At delta,epsilon>0 the test is smooth enough for stopped jump Ito.
Its endpoint growth is bounded uniformly for delta,epsilon<=1 by
C_q(1+|Y|^q+|D|^(q/(1+sigma))). Choose q<q'<sigma; the actual
stable-upper maximal increment bound gives conditional q' moments
and uniform integrability at localization stopping times. Remove
localization with this endpoint control and Fatou for the nonnegative
source term. The error in CBR4 costs at most
C_q T epsilon^(1+q)/delta on a finite horizon.

Keep delta FIXED and let epsilon decrease to zero. The endpoint
difference even satisfies the uniform bound
|U_(delta,epsilon)-U_delta|<=C_q epsilon^q by condition1.
The positive right side converges pointwise to
2eta_delta(D)|Y|^(q+1), so Fatou suffices. In particular no moment of
order q+1 is assumed in this passage. The commutator error vanishes.

This leaves exactly the uniform one-sided tube estimate supplied by
CBR2, with the same finite source endpoint moments. The final
delta->0 passage to outgoing visit weights and buffered pair tubes
is the already audited BPT argument.

## CBR4. Consequence for the all-small-power angular construction

The restriction (q-2)/(1+sigma)>-1 was needed only if one tried to
make the D-convolved potential itself C2 in Y. CBR does not take that
C2 limit. It applies smooth Ito with epsilon>0 and removes epsilon
through CBR4 at each fixed delta. Therefore this restriction is
unnecessary for the angular lift.

Once AAP's positive angular inequality and uniform small-q row window
are established, their actual-law transfer works for ALL 0<sigma<2,
including q+sigma<=1. It yields each fixed q>0 in the constructed
range, hence all bounded-velocity trace exponents p>1 by comparison.
The row window remains a near-CONSTANT full row class; CBR makes no
new assertion for arbitrary contrast or broad scalar amplitude ranges.
The p=1 endpoint and arbitrary-source domination remain outside it.
